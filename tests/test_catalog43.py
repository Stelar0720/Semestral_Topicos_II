from datetime import date, timedelta
import pytest


def product(client, name='Equipo', kind='good', price=5000):
    r = client.post('/api/products', json={'name': name, 'reference': 'REF', 'kind': kind, 'cost_cents': 1000, 'price_cents': price, 'description': 'Ficticio', 'active': True})
    assert r.status_code == 201, r.text
    return r.json()


def customer(client):
    r = client.post('/api/clients', json={'name': 'Cliente ficticio', 'payment_term': 15})
    assert r.status_code == 201, r.text
    return r.json()


def detailed(client, client_id, lines, rate=7):
    return client.post('/api/invoices', json={'client_id': client_id, 'number': 'DET-001', 'issue_date': date.today().isoformat(), 'lines': lines, 'tax_rate': rate})


def test_product_creation_edit_archive_and_reactivate(client):
    p = product(client)
    service = product(client, 'Soporte', 'service')
    assert service['kind'] == 'service'
    data = {**p, 'name': 'Equipo actualizado', 'active': False}
    assert client.put(f"/api/products/{p['id']}", json=data).status_code == 200
    assert client.get(f"/api/products/{p['id']}").json()['active'] is False
    data['active'] = True
    assert client.put(f"/api/products/{p['id']}", json=data).json()['active'] is True


@pytest.mark.parametrize('change', [{'kind': 'otro'}, {'price_cents': -1}, {'cost_cents': -1}, {'name': ''}])
def test_invalid_product_rejected(client, change):
    data = {'name': 'Bien', 'kind': 'good', 'price_cents': 100, **change}
    assert client.post('/api/products', json=data).status_code in (400, 422)


def test_detailed_invoice_calculation_history_and_payment(client):
    c = customer(client)
    p = product(client, price=5000)
    q = product(client, 'Servicio', 'service', 2500)
    lines = [{'product_id': p['id'], 'description': 'Equipo histórico', 'quantity': 2, 'unit_price_cents': 4000}, {'product_id': q['id'], 'description': 'Servicio histórico', 'quantity': 1, 'unit_price_cents': 2500}]
    r = detailed(client, c['id'], lines)
    assert r.status_code == 201, r.text
    inv = client.get(f"/api/invoices/{r.json()['id']}").json()
    assert inv['subtotal_cents'] == 10500
    assert inv['tax_cents'] == 735
    assert inv['total_cents'] == 11235
    assert inv['due_date'] == (date.today() + timedelta(days=15)).isoformat()
    assert client.get('/api/dashboard').json()['total_pending_cents'] == 11235
    assert client.post(f"/api/invoices/{inv['id']}/payments", json={'amount_cents': 1235, 'reference': 'Pago', 'date': date.today().isoformat()}).status_code == 201
    assert client.get('/api/dashboard').json()['total_pending_cents'] == 10000
    assert client.put(f"/api/products/{p['id']}", json={**p, 'name': 'Nuevo nombre', 'price_cents': 9999, 'active': False}).status_code == 200
    saved = client.get(f"/api/invoices/{inv['id']}").json()
    assert saved['lines'][0]['description'] == 'Equipo histórico'
    assert saved['lines'][0]['unit_price_cents'] == 4000


def test_archived_product_and_invalid_quantity_rejected(client):
    c = customer(client)
    p = product(client)
    assert client.put(f"/api/products/{p['id']}", json={**p, 'active': False}).status_code == 200
    line = {'product_id': p['id'], 'description': 'X', 'quantity': 1, 'unit_price_cents': 100}
    assert detailed(client, c['id'], [line]).status_code in (400, 409, 422)
    assert client.put(f"/api/products/{p['id']}", json={**p, 'active': True}).status_code == 200
    line['quantity'] = 0
    assert detailed(client, c['id'], [line]).status_code in (400, 422)


def test_rounding_tax_and_zero_rate(client):
    c = customer(client)
    p = product(client, price=1)
    line = {'product_id': p['id'], 'description': 'X', 'quantity': 1, 'unit_price_cents': 1}
    r = detailed(client, c['id'], [line])
    assert r.status_code == 201, r.text
    assert client.get(f"/api/invoices/{r.json()['id']}").json()['tax_cents'] == 0


def test_restricted_client_cannot_create_detailed_invoice(client):
    c = customer(client)
    p = product(client)
    assert client.post(f"/api/clients/{c['id']}/restriction", json={'reason': 'Manual'}).status_code == 200
    line = {'product_id': p['id'], 'description': 'Equipo', 'quantity': 1, 'unit_price_cents': 100}
    assert detailed(client, c['id'], [line]).status_code in (400, 403, 409, 422)


def test_empty_database_has_no_commercial_data_and_zero_dashboard(client):
    assert client.get('/api/clients').json() == []
    assert client.get('/api/products').json() == []
    assert client.get('/api/invoices').json() == []
    assert client.get('/api/dashboard').json()['total_pending_cents'] == 0
    assert client.get('/api/policy').status_code == 200


@pytest.mark.parametrize('change', [{'quantity': True}, {'quantity': 1.5}, {'unit_price_cents': True}, {'description': '   '}])
def test_invalid_line_fields_rejected(client, change):
    c = customer(client)
    p = product(client)
    line = {'product_id': p['id'], 'description': 'Equipo', 'quantity': 1, 'unit_price_cents': 100, **change}
    assert detailed(client, c['id'], [line]).status_code in (400, 422)


@pytest.mark.parametrize('rate,price,expected', [(0, 150, 0), (7, 50, 4), (7, 49, 3)])
def test_itbms_rounding_boundaries(client, rate, price, expected):
    c = customer(client)
    p = product(client, price=price)
    line = {'product_id': p['id'], 'description': 'Artículo', 'quantity': 1, 'unit_price_cents': price}
    r = detailed(client, c['id'], [line], rate)
    assert r.status_code == 201, r.text
    inv = client.get(f"/api/invoices/{r.json()['id']}").json()
    assert inv['tax_cents'] == expected
    assert inv['total_cents'] == price + expected


def test_detailed_invoice_overdue_alert_and_credit_restriction(client):
    c = customer(client)
    p = product(client)
    line = {'product_id': p['id'], 'description': 'Bien', 'quantity': 1, 'unit_price_cents': 5000}
    r = client.post('/api/invoices', json={'client_id': c['id'], 'number': 'DET-MORA', 'issue_date': (date.today()-timedelta(days=50)).isoformat(), 'lines': [line], 'tax_rate': 0})
    assert r.status_code == 201, r.text
    assert client.post('/api/evaluate').status_code == 200
    assert client.get(f"/api/clients/{c['id']}").json()['restricted'] is True
    assert any(a['invoice_id'] == r.json()['id'] and a['state'] == 'active' for a in client.get('/api/alerts').json())


def test_demo_products_and_invoice_lines_reproducible(monkeypatch, tmp_path):
    import sqlite3
    from app import seed
    path = tmp_path / 'demo.db'
    monkeypatch.setattr(seed, 'DEMO', path)
    seed.seed()
    def snapshot():
        with sqlite3.connect(path) as db:
            products = db.execute('SELECT name, kind, price_cents FROM products ORDER BY id').fetchall()
            lines = db.execute('SELECT description, quantity, unit_price_cents, amount_cents FROM invoice_lines ORDER BY id').fetchall()
        return products, lines
    before = snapshot()
    assert len(before[0]) >= 2 and len(before[1]) >= 1
    seed.seed(reset=True)
    assert snapshot() == before
