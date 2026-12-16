from datetime import date, timedelta

import pytest
import shutil
import subprocess
from pathlib import Path


def create_customer(client, name):
    response = client.post('/api/clients', json={'name': name, 'payment_term': 0})
    assert response.status_code == 201, response.text
    return response.json()


def create_invoice(client, customer_id, number, total=10000):
    response = client.post('/api/invoices', json={
        'client_id': customer_id, 'number': number,
        'issue_date': date.today().isoformat(), 'total_cents': total,
    })
    assert response.status_code == 201, response.text
    return response.json()


def create_promise(client, customer_id, invoice_id, amount):
    return client.post('/api/promises', json={
        'client_id': customer_id, 'invoice_id': invoice_id,
        'due_date': (date.today() + timedelta(days=5)).isoformat(),
        'amount_cents': amount,
    })


@pytest.mark.parametrize('days', [-1, 1, -365, 365])
def test_dashboard_rejects_unsupported_noncurrent_dates(client, days):
    response = client.get('/api/dashboard', params={'as_of': (date.today() + timedelta(days=days)).isoformat()})
    assert response.status_code in (400, 422), response.text


def test_dashboard_accepts_current_date_and_rejects_bad_date(client):
    current = client.get('/api/dashboard', params={'as_of': date.today().isoformat()})
    assert current.status_code == 200
    assert client.get('/api/dashboard', params={'as_of': 'fecha-invalida'}).status_code == 422


def test_promise_customer_invoice_must_match_and_persists(client):
    customer = create_customer(client, 'Bosque ficticio')
    other = create_customer(client, 'Otro ficticio')
    invoice = create_invoice(client, customer['id'], 'PROM-FASE4')
    assert create_promise(client, other['id'], invoice['id'], 1000).status_code == 422
    response = create_promise(client, customer['id'], invoice['id'], 1000)
    assert response.status_code == 201, response.text
    persisted = next(p for p in client.get('/api/promises').json() if p['id'] == response.json()['id'])
    assert persisted['client_id'] == customer['id']
    assert persisted['invoice_id'] == invoice['id']


def test_payment_is_not_credited_to_two_simultaneous_promises(client):
    customer = create_customer(client, 'Bosque ficticio')
    invoice = create_invoice(client, customer['id'], 'DOS-PROMESAS')
    specific = create_promise(client, customer['id'], invoice['id'], 4000)
    general = create_promise(client, customer['id'], None, 4000)
    assert specific.status_code == general.status_code == 201
    payment = client.post(f"/api/invoices/{invoice['id']}/payments", json={
        'amount_cents': 4000, 'date': date.today().isoformat(), 'reference': 'SIMUL-1',
    })
    assert payment.status_code == 201, payment.text
    promises = {p['id']: p for p in client.get('/api/promises').json()}
    assert promises[specific.json()['id']]['paid_cents'] == 4000
    assert promises[specific.json()['id']]['state'] == 'fulfilled'
    assert promises[general.json()['id']]['paid_cents'] == 0
    assert promises[general.json()['id']]['state'] == 'active'
    payment = client.post(f"/api/invoices/{invoice['id']}/payments", json={
        'amount_cents': 3000, 'date': date.today().isoformat(), 'reference': 'SIMUL-2',
    })
    assert payment.status_code == 201, payment.text
    promises = {p['id']: p for p in client.get('/api/promises').json()}
    assert promises[general.json()['id']]['paid_cents'] == 3000
    assert sum(p['paid_cents'] for p in promises.values()) <= 7000


def test_ineligible_invoice_promise_does_not_block_eligible_general_promise(client):
    customer = create_customer(client, 'Bosque ficticio')
    invoice = create_invoice(client, customer['id'], 'PAGO-FECHA')
    specific = create_promise(client, customer['id'], invoice['id'], 4000)
    general = create_promise(client, customer['id'], None, 4000)
    assert specific.status_code == general.status_code == 201
    # Payment is backdated to yesterday; specific promise was created today,
    # while the general promise was created earlier and is eligible.
    import sqlite3
    with sqlite3.connect(client.database_path) as db:
        db.execute('UPDATE invoices SET issue_date = ? WHERE id = ?', ((date.today() - timedelta(days=3)).isoformat(), invoice['id']))
        db.execute('UPDATE promises SET created_date = ? WHERE id = ?', ((date.today() - timedelta(days=2)).isoformat(), general.json()['id']))
    response = client.post(f"/api/invoices/{invoice['id']}/payments", json={
        'amount_cents': 1000, 'date': (date.today() - timedelta(days=1)).isoformat(), 'reference': 'ANTERIOR-PROMESA',
    })
    assert response.status_code == 201, response.text
    promises = {p['id']: p for p in client.get('/api/promises').json()}
    assert promises[specific.json()['id']]['paid_cents'] == 0
    assert promises[general.json()['id']]['paid_cents'] == 1000


def test_excess_payment_is_not_transferred_to_another_promise(client):
    customer = create_customer(client, 'Cliente ficticio')
    invoice = create_invoice(client, customer['id'], 'EXCESO-COMPROMISO')
    specific = create_promise(client, customer['id'], invoice['id'], 2000)
    general = create_promise(client, customer['id'], None, 4000)
    assert specific.status_code == general.status_code == 201
    payment = client.post(f"/api/invoices/{invoice['id']}/payments", json={
        'amount_cents': 5000, 'date': date.today().isoformat(), 'reference': 'ABONO-EXCEDENTE',
    })
    assert payment.status_code == 201, payment.text
    promises = {p['id']: p for p in client.get('/api/promises').json()}
    assert promises[specific.json()['id']]['paid_cents'] == 2000
    assert promises[general.json()['id']]['paid_cents'] == 0
    assert client.get(f"/api/invoices/{invoice['id']}").json()['balance_cents'] == 5000


@pytest.mark.skipif(shutil.which('node') is None, reason='Node.js no está disponible para la regresión JavaScript')
def test_promise_form_preselects_context_and_filters_invoices():
    # Execute the actual form function in Node with minimal DOM stand-ins; this
    # tests option generation, not rendering, layout, or a real browser.
    js = r"""
const fs = require('fs'); const vm = require('vm'); const assert = require('assert');
const controls = {client:{}, invoice:{innerHTML:''}}; let form = '';
const dialog = {querySelector(s) {return s.includes('client_id') ? controls.client : controls.invoice;}};
const context = {console, Intl, Date, document: {querySelector(s) {return s==='#modal' ? dialog : {};}, addEventListener() {}}, window:{setTimeout(){},addEventListener(){}}, fetch(){throw Error('unexpected request')}};
vm.createContext(context);
let code = fs.readFileSync('app/static/app.js','utf8');
code = code.replace("$('#menu').onclick=()=>document.body.classList.toggle('menu-open');load('dashboard');",'');
code += `\nclients=[{id:1,name:'Alfa'},{id:2,name:'Bosque'}];
invoices=[{id:10,client_id:1,number:'A',client_name:'Alfa'},{id:20,client_id:2,number:'B',client_name:'Bosque'}];
modal=(title,fields)=>{ globalThis.captured=fields; };
activeClient=2; promiseForm();`;
vm.runInContext(code, context);
form = context.captured;
assert.match(form, /value="2"\s+selected/);
assert.match(form, /value="20"/);
assert.doesNotMatch(form, /value="10"/);
vm.runInContext('promiseForm(null,20)', context);
assert.match(context.captured, /value="2"\s+selected/);
assert.match(context.captured, /value="20"\s+selected/);
controls.client.onchange({target:{value:'1'}});
assert.match(controls.invoice.innerHTML, /value="10"/);
assert.doesNotMatch(controls.invoice.innerHTML, /value="20"/);
"""
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(['node', '-e', js], cwd=root, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_default_business_policies_and_lift_after_overdue_debt_cleared(client):
    policy = client.get('/api/policy').json()
    assert policy == {'grace_days': 0, 'critical_days': 60, 'block_days': 30, 'lift_days': 29, 'preventive_days': 7, 'overdue_threshold_cents': 1000000}
    customer = create_customer(client, 'Bosque ficticio')
    overdue = client.post('/api/invoices', json={
        'client_id': customer['id'], 'number': 'BOSQUE-MORA',
        'issue_date': (date.today() - timedelta(days=61)).isoformat(), 'total_cents': 10000,
    }).json()
    assert client.get(f"/api/clients/{customer['id']}").json()['restricted'] is True
    alerts = client.get('/api/alerts').json()
    assert any(a['invoice_id'] == overdue['id'] and a['severity'] == 'critical' and a['state'] == 'active' for a in alerts)
    response = client.post(f"/api/invoices/{overdue['id']}/payments", json={
        'amount_cents': 10000, 'date': date.today().isoformat(), 'reference': 'BOSQUE-SALDO',
    })
    assert response.status_code == 201, response.text
    result = client.get(f"/api/clients/{customer['id']}").json()
    assert result['restricted'] is False
    assert result['pending_cents'] == 0


@pytest.mark.parametrize('lift_days,expected_after_first', [(29, False), (3, True)])
def test_automatic_release_respects_remaining_debt_and_configured_policy(client, lift_days, expected_after_first):
    policy = client.get('/api/policy').json()
    policy['lift_days'] = lift_days
    assert client.put('/api/policy', json=policy).status_code == 200
    customer = create_customer(client, 'Cliente ficticio con dos facturas')
    def add_invoice(number, days):
        response = client.post('/api/invoices', json={
            'client_id': customer['id'], 'number': number, 'total_cents': 10000,
            'issue_date': (date.today() - timedelta(days=days)).isoformat(),
        })
        assert response.status_code == 201, response.text
        return response.json()
    recent = add_invoice('MORA-10', 10)
    old = add_invoice('MORA-40', 40)
    assert client.get(f"/api/clients/{customer['id']}").json()['restricted'] is True
    def pay_invoice(invoice, reference):
        return client.post(f"/api/invoices/{invoice['id']}/payments", json={
            'amount_cents': 10000, 'date': date.today().isoformat(), 'reference': reference,
        })
    assert pay_invoice(old, 'PAGO-MORA-40').status_code == 201
    assert client.get(f"/api/clients/{customer['id']}").json()['restricted'] is expected_after_first
    assert pay_invoice(recent, 'PAGO-MORA-10').status_code == 201
    assert client.get(f"/api/clients/{customer['id']}").json()['restricted'] is False


def test_manual_restriction_is_not_lifted_after_automatic_condition_clears(client):
    customer = create_customer(client, 'Cliente ficticio')
    invoice = create_invoice(client, customer['id'], 'MANUAL-AL-DIA')
    assert client.post(f"/api/clients/{customer['id']}/restriction", json={'reason': 'Revisión manual'}).status_code == 200
    assert client.post(f"/api/invoices/{invoice['id']}/payments", json={
        'amount_cents': 10000, 'date': date.today().isoformat(), 'reference': 'PAGO-MANUAL',
    }).status_code == 201
    assert client.get(f"/api/clients/{customer['id']}").json()['restricted'] is True
    assert client.post(f"/api/clients/{customer['id']}/lift", json={'reason': 'Autorización manual'}).status_code == 200
    assert client.get(f"/api/clients/{customer['id']}").json()['restricted'] is False
