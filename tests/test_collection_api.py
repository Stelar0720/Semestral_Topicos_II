from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor
import sqlite3

import pytest


def create_client(client, term=30, name="Cliente ficticio"):
    response = client.post("/api/clients", json={"name": name, "email": "", "phone": "", "payment_term": term})
    assert response.status_code in (200, 201), response.text
    return response.json()


def create_invoice(client, client_id, number, issue, amount=10000):
    response = client.post("/api/invoices", json={"client_id": client_id, "number": number, "issue_date": issue.isoformat(), "total_cents": amount})
    assert response.status_code in (200, 201), response.text
    return response.json()


def pay(client, invoice_id, amount, reference, paid_on):
    return client.post(f"/api/invoices/{invoice_id}/payments", json={"amount_cents": amount, "reference": reference, "date": paid_on.isoformat()})


@pytest.mark.parametrize("term", [0, 15, 30, 45, 60])
def test_due_date_for_each_term_across_year_boundary(client, term):
    customer = create_client(client, term)
    invoice = create_invoice(client, customer["id"], f"FACT-{term}", date(2026, 12, 20))
    assert invoice["due_date"] == (date(2026, 12, 20) + timedelta(days=term)).isoformat()


def test_invalid_credit_term_is_rejected(client):
    response = client.post("/api/clients", json={"name": "Cliente ficticio", "payment_term": 20})
    assert response.status_code in (400, 422)


def test_invoice_term_is_frozen_after_customer_update(client):
    customer = create_client(client, 15)
    first = create_invoice(client, customer["id"], "FACT-PLAZO-1", date.today())
    response = client.put(f"/api/clients/{customer['id']}", json={"name": "Cliente ficticio", "email": "", "phone": "", "payment_term": 60})
    assert response.status_code == 200
    second = create_invoice(client, customer["id"], "FACT-PLAZO-2", date.today())
    assert client.get(f"/api/invoices/{first['id']}").json()["due_date"] == (date.today() + timedelta(days=15)).isoformat()
    assert second["due_date"] == (date.today() + timedelta(days=60)).isoformat()


def test_invalid_policy_and_missing_invoice_are_rejected(client):
    policy = client.get("/api/policy").json()
    policy["lift_days"] = policy["block_days"]
    assert client.put("/api/policy", json=policy).status_code == 422
    assert client.get("/api/invoices/99999").status_code == 404
    assert pay(client, 99999, 100, "INEXISTENTE", date.today()).status_code == 404


def test_partial_full_and_excess_payments_affect_dashboard(client):
    today = date.today()
    customer = create_client(client, 0)
    invoice = create_invoice(client, customer["id"], "FACT-PAGO", today - timedelta(days=10))
    before = client.get("/api/dashboard", params={"as_of": today.isoformat()}).json()
    assert before["total_pending_cents"] == 10000
    assert before["total_overdue_cents"] == 10000
    assert before["delinquent_clients"] == 1
    assert pay(client, invoice["id"], 4000, "PAGO-1", today).status_code in (200, 201)
    after_partial = client.get("/api/dashboard", params={"as_of": today.isoformat()}).json()
    assert after_partial["total_pending_cents"] == 6000
    assert pay(client, invoice["id"], 6001, "PAGO-EXCESO", today).status_code in (400, 409, 422)
    assert pay(client, invoice["id"], 0, "PAGO-CERO", today).status_code in (400, 409, 422)
    assert pay(client, invoice["id"], -1, "PAGO-NEGATIVO", today).status_code in (400, 409, 422)
    assert pay(client, invoice["id"], 6000, "PAGO-1", today).status_code in (400, 409, 422)
    assert pay(client, invoice["id"], 6000, "PAGO-2", today).status_code in (200, 201)
    final = client.get("/api/dashboard", params={"as_of": today.isoformat()}).json()
    assert final["total_pending_cents"] == 0
    assert final["total_overdue_cents"] == 0
    assert final["delinquent_clients"] == 0


def test_aging_boundaries_and_dashboard_totals(client):
    today = date(2026, 12, 13)
    policy = client.get("/api/policy").json()
    policy["block_days"] = 3650
    assert client.put("/api/policy", json=policy).status_code == 200
    customer = create_client(client, 0)
    # Each invoice is 100 cents; today and the future belong to current.
    days = [-1, 0, 1, 7, 8, 15, 16, 30, 31, 60, 61]
    for index, overdue in enumerate(days):
        create_invoice(client, customer["id"], f"AGE-{index}", today - timedelta(days=overdue), 100)
    response = client.get("/api/dashboard", params={"as_of": today.isoformat()})
    assert response.status_code == 200
    data = response.json()
    assert data["total_pending_cents"] == 1100
    assert data["total_overdue_cents"] == 900
    assert data["aging"] == {"current": 200, "d1_7": 200, "d8_15": 200, "d16_30": 200, "d31_60": 200, "over_60": 100}
    assert sum(data["aging"].values()) == data["total_pending_cents"]


def test_alert_evaluation_is_idempotent(client):
    today = date.today()
    customer = create_client(client, 0)
    create_invoice(client, customer["id"], "FACT-MORA", today - timedelta(days=40))
    for _ in range(2):
        response = client.post("/api/evaluate")
        assert response.status_code == 200, response.text
    alerts = client.get("/api/dashboard", params={"as_of": today.isoformat()}).json()["alerts"]
    assert len(alerts) == 1


def test_simultaneous_payments_cannot_overdraw_balance(client):
    today = date.today()
    customer = create_client(client, 0)
    invoice = create_invoice(client, customer["id"], "FACT-CARRERA", today)
    with ThreadPoolExecutor(max_workers=2) as pool:
        responses = list(pool.map(lambda ref: pay(client, invoice["id"], 7000, ref, today), ("CONCURRENT-1", "CONCURRENT-2")))
    statuses = [r.status_code for r in responses]
    assert sum(s in (200, 201) for s in statuses) == 1, statuses
    assert sum(s in (400, 409, 422) for s in statuses) == 1, statuses
    assert client.get("/api/dashboard").json()["total_pending_cents"] == 3000


def test_credit_restriction_and_release_are_audited(client):
    today = date.today()
    customer = create_client(client, 0)
    invoice = create_invoice(client, customer["id"], "RESTRINGIDA", today - timedelta(days=40))
    assert client.post("/api/evaluate").status_code == 200
    detail = client.get(f"/api/clients/{customer['id']}").json()
    assert detail["restricted"] is True
    assert detail["restriction_history"][0]["action"] == "blocked"
    assert client.post(f"/api/clients/{customer['id']}/lift", json={"reason": "Solicitud"}).status_code == 409
    blocked = client.post("/api/invoices", json={"client_id": customer["id"], "number": "NO-AUTORIZADA", "issue_date": today.isoformat(), "total_cents": 100})
    assert blocked.status_code == 409
    assert pay(client, invoice["id"], 10000, "LIQUIDACION", today).status_code == 201
    detail = client.get(f"/api/clients/{customer['id']}").json()
    assert detail["restricted"] is False
    assert [event["action"] for event in detail["restriction_history"]] == ["lifted", "blocked"]


def test_promises_fulfilled_and_breached(client):
    today = date.today()
    customer = create_client(client, 0)
    paid_invoice = create_invoice(client, customer["id"], "PROMESA-PAGA", today)
    unpaid_invoice = create_invoice(client, customer["id"], "PROMESA-PENDIENTE", today)
    due = today + timedelta(days=1)
    for invoice in (paid_invoice, unpaid_invoice):
        response = client.post("/api/promises", json={"client_id": customer["id"], "invoice_id": invoice["id"], "due_date": due.isoformat(), "amount_cents": 4000})
        assert response.status_code == 201, response.text
    assert pay(client, paid_invoice["id"], 4000, "ABONO-PROMESA", today).status_code == 201
    # Seed an older due date directly in the isolated DB; the write API must use the real date.
    with sqlite3.connect(client.database_path) as db:
        db.execute("UPDATE promises SET created_date = ?, due_date = ? WHERE invoice_id = ?", ((today - timedelta(days=5)).isoformat(), (today - timedelta(days=1)).isoformat(), unpaid_invoice["id"]))
    assert client.post("/api/evaluate").status_code == 200
    states = {p["invoice_id"]: p["state"] for p in client.get("/api/promises").json()}
    assert states[paid_invoice["id"]] == "fulfilled"
    assert states[unpaid_invoice["id"]] == "breached"


def test_promise_and_reminder_cannot_reference_another_clients_invoice(client):
    today = date.today()
    owner = create_client(client, 0, "Cliente uno")
    other = create_client(client, 0, "Cliente dos")
    invoice = create_invoice(client, owner["id"], "FACT-AJENA", today)
    promise = client.post("/api/promises", json={"client_id": other["id"], "invoice_id": invoice["id"], "due_date": today.isoformat(), "amount_cents": 100})
    reminder = client.post("/api/reminders", json={"client_id": other["id"], "invoice_id": invoice["id"], "scheduled_date": today.isoformat(), "note": "Prueba"})
    assert promise.status_code == 422
    assert reminder.status_code == 422


def test_reminder_simulation_keeps_history(client):
    customer = create_client(client, 0)
    response = client.post("/api/reminders", json={"client_id": customer["id"], "scheduled_date": date.today().isoformat(), "note": "Recordatorio ficticio"})
    assert response.status_code == 201
    reminder_id = response.json()["id"]
    response = client.post(f"/api/reminders/{reminder_id}/simulate")
    assert response.status_code == 200
    assert response.json()["state"] == "simulated"
    history = client.get(f"/api/reminders/{reminder_id}/history").json()
    assert len(history) == 2
    assert "simulad" in history[-1]["note"].lower()


def test_policy_tolerance_changes_delinquency(client):
    today = date.today()
    customer = create_client(client, 0)
    create_invoice(client, customer["id"], "TOLERANCIA", today - timedelta(days=2))
    policy = client.get("/api/policy").json()
    policy["grace_days"] = 2
    assert client.put("/api/policy", json=policy).status_code == 200
    assert client.get("/api/dashboard").json()["delinquent_clients"] == 0
    policy["grace_days"] = 1
    assert client.put("/api/policy", json=policy).status_code == 200
    assert client.get("/api/dashboard").json()["delinquent_clients"] == 1


def test_data_persists_in_file_and_is_visible_to_new_connection(client):
    today = date.today()
    customer = create_client(client, 0)
    invoice = create_invoice(client, customer["id"], "FACT-PERSISTENTE", today)
    assert pay(client, invoice["id"], 2500, "PERSISTENTE", today).status_code == 201
    with sqlite3.connect(client.database_path) as db:
        row = db.execute("SELECT i.total_cents, SUM(p.amount_cents) FROM invoices i JOIN payments p ON p.invoice_id = i.id WHERE i.id = ? GROUP BY i.id", (invoice["id"],)).fetchone()
    assert row == (10000, 2500)


def test_future_query_cannot_mutate_promise_state(client):
    today = date.today()
    customer = create_client(client, 0)
    invoice = create_invoice(client, customer["id"], "PROMESA-FECHA", today)
    due = today + timedelta(days=1)
    response = client.post("/api/promises", json={"client_id": customer["id"], "invoice_id": invoice["id"], "due_date": due.isoformat(), "amount_cents": 1000})
    assert response.status_code == 201
    response = client.post("/api/evaluate", params={"as_of": (today + timedelta(days=30)).isoformat()})
    assert response.status_code in (200, 400, 422)
    assert client.get("/api/promises").json()[0]["state"] == "active"


def test_manual_credit_block_persists_until_explicitly_lifted(client):
    customer = create_client(client, 0)
    assert client.post(f"/api/clients/{customer['id']}/restriction", json={"reason": "Revisión manual"}).status_code == 200
    assert client.post("/api/evaluate").status_code == 200
    assert client.get(f"/api/clients/{customer['id']}").json()["restricted"] is True
    assert client.post(f"/api/clients/{customer['id']}/lift", json={"reason": "Validación concluida"}).status_code == 200
    assert client.get(f"/api/clients/{customer['id']}").json()["restricted"] is False


def test_preventive_alert_created_once_then_resolved_on_payment(client):
    today = date.today()
    customer = create_client(client, 15)
    invoice = create_invoice(client, customer["id"], "FACT-PREVENTIVA", today - timedelta(days=10))
    assert client.post("/api/evaluate").status_code == 200
    assert client.post("/api/evaluate").status_code == 200
    alerts = client.get("/api/alerts").json()
    preventive = [a for a in alerts if a["invoice_id"] == invoice["id"] and a["kind"] == "approaching_due"]
    assert len(preventive) == 1
    assert preventive[0]["state"] == "active"
    assert pay(client, invoice["id"], 10000, "PAGO-PREVENTIVA", today).status_code == 201
    alerts = client.get("/api/alerts").json()
    assert next(a for a in alerts if a["id"] == preventive[0]["id"])["state"] == "resolved"
