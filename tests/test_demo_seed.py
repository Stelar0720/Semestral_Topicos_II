import sqlite3

import pytest

from app import seed as demo


def test_bosque_digital_demo_end_to_end_in_isolated_database(monkeypatch, tmp_path):
    from datetime import date, timedelta
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from app.database import get_db
    from app.main import app

    path = tmp_path / 'demo.db'
    monkeypatch.setattr(demo, 'DEMO', path)
    demo.seed()
    engine = create_engine(f'sqlite:///{path.as_posix()}', connect_args={'check_same_thread': False})
    sessions = sessionmaker(bind=engine, expire_on_commit=False)

    def override_db():
        with sessions() as session:
            yield session

    app.dependency_overrides[get_db] = override_db
    try:
        with TestClient(app) as client:
            customer = next(c for c in client.get('/api/clients').json() if c['name'] == 'Bosque Digital (demo)')
            assert customer['delinquent'] is True and customer['restricted'] is True
            invoice = next(i for i in client.get('/api/invoices').json() if i['client_id'] == customer['id'])
            assert invoice['balance_cents'] == 380000
            assert any(a['invoice_id'] == invoice['id'] and a['state'] == 'active' for a in client.get('/api/alerts').json())
            before = client.get('/api/dashboard').json()
            assert before['total_pending_cents'] == 2150000
            promise = client.post('/api/promises', json={
                'client_id': customer['id'], 'invoice_id': invoice['id'],
                'due_date': (date.today() + timedelta(days=3)).isoformat(), 'amount_cents': 10000,
            })
            assert promise.status_code == 201, promise.text
            def payment(amount, ref):
                return client.post(f"/api/invoices/{invoice['id']}/payments", json={
                    'amount_cents': amount, 'date': date.today().isoformat(), 'reference': ref,
                })
            assert payment(10000, 'QA-PARCIAL').status_code == 201
            assert client.get('/api/dashboard').json()['total_pending_cents'] == 2140000
            assert next(p for p in client.get('/api/promises').json() if p['id'] == promise.json()['id'])['state'] == 'fulfilled'
            assert payment(370000, 'QA-COMPLETO').status_code == 201
            final = client.get(f"/api/clients/{customer['id']}").json()
            assert final['pending_cents'] == 0 and final['restricted'] is False
            assert any(e['action'] == 'lifted' for e in final['restriction_history'])
            assert client.get('/api/dashboard').json()['total_pending_cents'] == 1770000
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def test_demo_reset_restores_only_identified_demo(monkeypatch, tmp_path):
    path = tmp_path / "demo.db"
    monkeypatch.setattr(demo, "DEMO", path)
    demo.seed()
    with sqlite3.connect(path) as conn:
        before = conn.execute("SELECT COUNT(*) FROM clients").fetchone()[0]
        conn.execute("UPDATE invoices SET total_cents = 12345 WHERE number = 'DEMO-001'")
    with pytest.raises(RuntimeError):
        demo.seed()
    demo.seed(reset=True)
    with sqlite3.connect(path) as conn:
        assert conn.execute("SELECT COUNT(*) FROM clients").fetchone()[0] == before
        assert conn.execute("SELECT total_cents FROM invoices WHERE number = 'DEMO-001'").fetchone()[0] == 125000


def test_reset_refuses_database_without_demo_marker(monkeypatch, tmp_path):
    path = tmp_path / "foreign.db"
    with sqlite3.connect(path) as conn:
        conn.execute("CREATE TABLE personal_data (value TEXT)")
        conn.execute("INSERT INTO personal_data VALUES ('untouched')")
    monkeypatch.setattr(demo, "DEMO", path)
    with pytest.raises(RuntimeError, match="no identificada"):
        demo.seed(reset=True)
    with sqlite3.connect(path) as conn:
        assert conn.execute("SELECT value FROM personal_data").fetchall() == [("untouched",)]
