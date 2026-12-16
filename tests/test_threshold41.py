from datetime import date, timedelta
import sqlite3
import pytest
import shutil
import subprocess
from pathlib import Path


def customer(client, **extra):
    r = client.post('/api/clients', json={'name': 'Cliente ficticio', 'payment_term': 0, **extra})
    assert r.status_code == 201, r.text
    return r.json()


def invoice_raw(client, cid, number, amount, days):
    due = (date.today()-timedelta(days=days)).isoformat()
    with sqlite3.connect(client.database_path) as db:
        db.execute('INSERT INTO invoices (client_id, number, issue_date, due_date, total_cents) VALUES (?, ?, ?, ?, ?)', (cid,number,due,due,amount))


@pytest.mark.parametrize('total,overdue,days,expected', [
    (5000000,0,0,False),(1200000,800000,15,False),
    (1200000,999999,15,False),(1200000,1000000,15,True),
    (1200000,1100000,15,True),(50000,50000,30,True),
    (1500000,1200000,45,True),(1500000,900000,45,True),
    (1500000,900000,15,False),
])
def test_amount_and_age_independent(client,total,overdue,days,expected):
    c=customer(client)
    if overdue: invoice_raw(client,c['id'],'VENCIDA',overdue,days)
    if total>overdue: invoice_raw(client,c['id'],'VIGENTE',total-overdue,-5)
    assert client.post('/api/evaluate').status_code==200
    actual=client.get(f"/api/clients/{c['id']}").json()
    assert actual['restricted'] is expected
    assert actual['overdue_cents']==overdue
    causes=set(actual['restriction_causes'])
    assert ('saldo_vencido' in causes)==(overdue>=1000000)
    assert ('antiguedad' in causes)==(days>=30 and overdue>0)
    assert client.get('/api/dashboard').json()['total_overdue_cents']==overdue


def test_client_threshold_override_remove_and_general_change(client):
    c=customer(client,overdue_threshold_cents=1500000)
    invoice_raw(client,c['id'],'UMBRAL',1100000,15)
    client.post('/api/evaluate')
    assert not client.get(f"/api/clients/{c['id']}").json()['restricted']
    payload={'name':c['name'],'email':'','phone':'','payment_term':0,'overdue_threshold_cents':900000}
    assert client.put(f"/api/clients/{c['id']}",json=payload).status_code==200
    data=client.get(f"/api/clients/{c['id']}").json()
    assert data['restricted'] and data['effective_threshold_cents']==900000
    payload['overdue_threshold_cents']=None
    assert client.put(f"/api/clients/{c['id']}",json=payload).status_code==200
    assert client.get(f"/api/clients/{c['id']}").json()['effective_threshold_cents']==1000000
    p=client.get('/api/policy').json(); p['overdue_threshold_cents']=1200000
    assert client.put('/api/policy',json=p).status_code==200
    assert not client.get(f"/api/clients/{c['id']}").json()['restricted']


def test_alert_deduplication_resolution_and_reactivation(client):
    c=customer(client); invoice_raw(client,c['id'],'MORA',1100000,15)
    for _ in range(2): assert client.post('/api/evaluate').status_code==200
    alerts=lambda:[a for a in client.get('/api/alerts').json() if a['client_id']==c['id'] and a['kind']=='high_overdue_balance']
    assert len(alerts())==1 and alerts()[0]['state']=='active' and alerts()[0]['invoice_id'] is None
    inv=next(i for i in client.get('/api/invoices').json() if i['client_id']==c['id'])
    r=client.post(f"/api/invoices/{inv['id']}/payments",json={'amount_cents':200000,'date':date.today().isoformat(),'reference':'PAGO-41'})
    assert r.status_code==201, r.text
    assert alerts()[0]['state']=='resolved'
    invoice_raw(client,c['id'],'REACTIVA',200000,10)
    client.post('/api/evaluate')
    assert sum(a['state']=='active' for a in alerts())==1


def test_manual_lift_cannot_bypass_automatic_cause(client):
    c=customer(client); invoice_raw(client,c['id'],'MANUAL',1100000,15)
    assert client.post(f"/api/clients/{c['id']}/restriction",json={'reason':'Revisión'}).status_code==200
    client.post('/api/evaluate')
    r=client.post(f"/api/clients/{c['id']}/lift",json={'reason':'Intento'})
    assert r.status_code==409


def test_overdue_sum_excludes_other_clients_paid_and_current(client):
    c=customer(client); other=customer(client)
    invoice_raw(client,c['id'],'VENCIDA-C',700000,10)
    invoice_raw(client,c['id'],'VIGENTE-C',900000,-10)
    invoice_raw(client,other['id'],'OTRO-C',800000,10)
    paid=client.post('/api/invoices',json={'client_id':c['id'],'number':'PAGADA-C','issue_date':date.today().isoformat(),'total_cents':300000}).json()
    r=client.post(f"/api/invoices/{paid['id']}/payments",json={'amount_cents':300000,'date':date.today().isoformat(),'reference':'PAGADA-41'})
    assert r.status_code==201
    client.post('/api/evaluate')
    assert client.get(f"/api/clients/{c['id']}").json()['overdue_cents']==700000
    assert not client.get(f"/api/clients/{c['id']}").json()['restricted']
    assert client.get('/api/dashboard').json()['total_overdue_cents']==1500000


def test_manual_hold_records_disappearing_automatic_cause_once(client):
    c=customer(client); invoice_raw(client,c['id'],'MANUAL-AUTO',1100000,15)
    client.post('/api/evaluate')
    assert client.post(f"/api/clients/{c['id']}/restriction",json={'reason':'Manual'}).status_code==200
    inv=next(i for i in client.get('/api/invoices').json() if i['client_id']==c['id'])
    assert client.post(f"/api/invoices/{inv['id']}/payments",json={'amount_cents':200000,'date':date.today().isoformat(),'reference':'MANUAL-41'}).status_code==201
    before=client.get(f"/api/clients/{c['id']}").json()
    assert before['restricted'] and 'manual' in before['restriction_causes']
    assert 'saldo_vencido' not in before['restriction_causes']
    assert any(x['action']=='causes_changed' for x in before['restriction_history'])
    client.post('/api/evaluate'); client.post('/api/evaluate')
    after=client.get(f"/api/clients/{c['id']}").json()
    assert len(after['restriction_history'])==len(before['restriction_history'])


def test_existing_partial_database_is_rejected_without_modification(monkeypatch,tmp_path):
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    import app.main as main
    path=tmp_path/'foreign.db'
    with sqlite3.connect(path) as db:
        db.execute('CREATE TABLE personal_data (value TEXT)')
        db.execute("INSERT INTO personal_data VALUES ('conservar')")
    engine=create_engine(f'sqlite:///{path.as_posix()}')
    monkeypatch.setattr(main,'engine',engine)
    with pytest.raises(RuntimeError,match='marcador|identificada'):
        with TestClient(main.app): pass
    engine.dispose()
    with sqlite3.connect(path) as db:
        assert db.execute('SELECT value FROM personal_data').fetchall()==[('conservar',)]
        assert db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()==[('personal_data',)]


def test_existing_empty_file_is_rejected_without_modification(monkeypatch,tmp_path):
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    import app.main as main
    path=tmp_path/'empty.db'; path.touch()
    engine=create_engine(f'sqlite:///{path.as_posix()}')
    monkeypatch.setattr(main,'engine',engine)
    with pytest.raises(RuntimeError,match='marcador|identificada'):
        with TestClient(main.app): pass
    engine.dispose()
    assert path.stat().st_size==0


def test_threshold_configuration_survives_new_sqlite_connection(client):
    c=customer(client,overdue_threshold_cents=1500000)
    p=client.get('/api/policy').json(); p['overdue_threshold_cents']=1200000
    assert client.put('/api/policy',json=p).status_code==200
    with sqlite3.connect(client.database_path) as db:
        assert db.execute('SELECT overdue_threshold_cents FROM clients WHERE id=?',(c['id'],)).fetchone()[0]==1500000
        assert db.execute('SELECT overdue_threshold_cents FROM policy WHERE id=1').fetchone()[0]==1200000


def test_symlink_database_is_rejected(monkeypatch,tmp_path):
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    import app.main as main
    target=tmp_path/'target.db'; target.write_bytes(b'')
    link=tmp_path/'link.db'
    try:
        link.symlink_to(target)
    except OSError:
        pytest.skip('Sistema no permite crear enlaces simbólicos')
    engine=create_engine(f'sqlite:///{link.as_posix()}')
    monkeypatch.setattr(main,'engine',engine)
    with pytest.raises(RuntimeError,match='enlace'):
        with TestClient(main.app): pass
    engine.dispose()
    assert target.stat().st_size==0


def test_new_database_file_initializes_with_marker(monkeypatch,tmp_path):
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    import app.main as main
    path=tmp_path/'new.db'
    engine=create_engine(f'sqlite:///{path.as_posix()}',connect_args={'check_same_thread':False})
    monkeypatch.setattr(main,'engine',engine)
    monkeypatch.setattr(main,'SessionLocal',sessionmaker(bind=engine))
    with TestClient(main.app): pass
    engine.dispose()
    with sqlite3.connect(path) as db:
        assert db.execute('SELECT marker FROM demo_marker').fetchone()==('CobraTo fictional demo v1',)
        assert db.execute("SELECT name FROM sqlite_master WHERE name='clients'").fetchone()


@pytest.mark.skipif(shutil.which('node') is None, reason='Node.js no disponible')
def test_ui_money_conversion_and_policy_hold_label():
    js=r"""
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let code=fs.readFileSync('app/static/app.js','utf8');
const ctx={console,Intl,Date,document:{querySelector:()=>({}),addEventListener(){}},window:{setTimeout(){},addEventListener(){}}};
vm.createContext(ctx);
code=code.replace("$('#menu').onclick=()=>document.body.classList.toggle('menu-open');load('dashboard');",'');
code+=`\nif(thresholdCents('9999.99')!==999999||thresholdCents('10000.00')!==1000000)throw Error('centavos');
if(!restrictionText({restricted:true,restriction_causes:[]}).includes('levantamiento'))throw Error('retencion');
if(restrictionText({restricted:false,restriction_causes:[]})!=='Ninguno')throw Error('sin retencion');`;
vm.runInContext(code,ctx);
"""
    r=subprocess.run(['node','-e',js],cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True)
    assert r.returncode==0, r.stderr


def test_seed_refuses_existing_unmarked_empty_file(monkeypatch,tmp_path):
    from app import seed
    path=tmp_path/'unmarked.db'; path.touch()
    monkeypatch.setattr(seed,'DEMO',path)
    with pytest.raises(RuntimeError,match='identificada|marcador'):
        seed.seed(reset=True)
    assert path.stat().st_size==0


def test_old_marked_demo_rejected_then_explicitly_restored(monkeypatch,tmp_path):
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    import app.main as main
    from app import seed
    path=tmp_path/'old-demo.db'
    with sqlite3.connect(path) as db:
        db.execute('CREATE TABLE demo_marker (marker TEXT NOT NULL)')
        db.execute('INSERT INTO demo_marker VALUES (?)',(seed.MARKER,))
        db.execute('CREATE TABLE clients (id INTEGER PRIMARY KEY)')
        db.execute('INSERT INTO clients (id) VALUES (123)')
    engine=create_engine(f'sqlite:///{path.as_posix()}')
    monkeypatch.setattr(main,'engine',engine)
    with pytest.raises(RuntimeError,match='Esquema'):
        with TestClient(main.app): pass
    engine.dispose()
    with sqlite3.connect(path) as db:
        assert db.execute('SELECT id FROM clients').fetchall()==[(123,)]
    monkeypatch.setattr(seed,'DEMO',path)
    seed.seed(reset=True)
    with sqlite3.connect(path) as db:
        assert 'overdue_threshold_cents' in {row[1] for row in db.execute('PRAGMA table_info(clients)')}
        assert db.execute('SELECT COUNT(*) FROM clients').fetchone()[0]==6
