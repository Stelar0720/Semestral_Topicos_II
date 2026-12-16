from datetime import date


def test_manual_history_payment_and_duplicate_number(client):
    customer = client.post('/api/clients', json={'name': 'Prueba ficticia', 'payment_term': 30}).json()
    payload = {'client_id': customer['id'], 'number': 'HIST-UX-001', 'issue_date': date.today().isoformat(), 'total_cents': 10000}
    created = client.post('/api/invoices', json=payload)
    assert created.status_code == 201
    assert client.post('/api/invoices', json=payload).status_code == 409
    invoice_id = created.json()['id']
    before = client.get(f'/api/invoices/{invoice_id}').json()
    assert before['lines'] == [] and before['total_cents'] == 10000
    payment = client.post(f'/api/invoices/{invoice_id}/payments', json={'amount_cents': 2500, 'date': date.today().isoformat(), 'reference': 'PAGO-UX'})
    assert payment.status_code == 201
    after = client.get(f'/api/invoices/{invoice_id}').json()
    assert after['balance_cents'] == 7500 and after['lines'] == []
