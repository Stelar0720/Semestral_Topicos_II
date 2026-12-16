"""Reproducible fictional demo. Only the project's marked demo.db can be reset."""
import argparse
import sqlite3
from datetime import date, timedelta
from pathlib import Path
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from .database import Base
from .models import Client, Invoice, Payment, Promise, Reminder, Product, InvoiceLine
from .services import evaluate

DEMO = Path(__file__).resolve().parent.parent / "demo.db"
MARKER = "CobraTo fictional demo v1"

def seed(reset=False):
    if DEMO.is_symlink():
        raise RuntimeError("La base demo no puede ser un enlace simbólico")
    exists = DEMO.exists()
    with sqlite3.connect(DEMO) as conn:
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if exists and not tables:
            raise RuntimeError("Base existente sin marcador de demostración; no se modificó")
        if tables:
            if "demo_marker" not in tables:
                raise RuntimeError("Base no identificada como demo; no se modificó")
            marker = conn.execute("SELECT marker FROM demo_marker").fetchall()
            if marker != [(MARKER,)]:
                raise RuntimeError("Marcador demo inválido; no se modificó")
            if not reset:
                raise RuntimeError("La demo ya existe; use --reset si desea restaurarla")
        else:
            conn.execute("CREATE TABLE demo_marker (marker TEXT NOT NULL)")
            conn.execute("INSERT INTO demo_marker VALUES (?)", (MARKER,))
    engine = create_engine("sqlite:///" + str(DEMO).replace("\\", "/"), connect_args={"check_same_thread": False})
    if exists and reset:
        Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    today = date.today()
    with Session(engine) as db:
        clients = [Client(name="Luna Comercial (demo)", email="luna@example.invalid", phone="000-1001", payment_term=30),
                   Client(name="Nube Azul (demo)", email="nube@example.invalid", phone="000-1002", payment_term=15),
                   Client(name="Bosque Digital (demo)", email="bosque@example.invalid", phone="000-1003", payment_term=60),
                   Client(name="Sol del Valle (demo)", email="sol@example.invalid", phone="000-1004", payment_term=0),
                   Client(name="Río Claro (demo)", email="rio@example.invalid", phone="000-1005", payment_term=45),
                   Client(name="Horizonte Ficticio (demo)", email="horizonte@example.invalid", phone="000-1006", payment_term=30)]
        db.add_all(clients); db.flush()
        def invoice(client, number, due_offset, amount):
            due = today + timedelta(days=due_offset)
            row = Invoice(client_id=client.id, number=number, issue_date=due-timedelta(days=client.payment_term), due_date=due, total_cents=amount)
            db.add(row); db.flush(); return row
        products = [Product(name="Equipo ficticio", reference="DEMO-BIEN", kind="good", cost_cents=80000, price_cents=125000, description="Bien ficticio", active=True), Product(name="Servicio ficticio", reference="DEMO-SERV", kind="service", price_cents=75000, description="Servicio ficticio", active=True)]
        db.add_all(products); db.flush()
        upcoming = invoice(clients[0], "DEMO-001", 5, 125000)
        upcoming.subtotal_cents = 125000
        upcoming.tax_rate = 0
        upcoming.tax_cents = 0
        db.add(InvoiceLine(invoice_id=upcoming.id, product_id=products[0].id, description="Equipo ficticio", quantity=1, unit_price_cents=125000, amount_cents=125000))
        overdue = invoice(clients[1], "DEMO-002", -45, 250000)
        old = invoice(clients[2], "DEMO-003", -75, 380000)
        paid = invoice(clients[3], "DEMO-004", -3, 90000)
        partial = invoice(clients[4], "DEMO-005", -12, 160000)
        invoice(clients[0], "DEMO-006", 18, 75000)
        invoice(clients[5], "DEMO-007", -15, 1100000)
        invoice(clients[5], "DEMO-008", 10, 100000)
        db.add_all([Payment(invoice_id=paid.id, amount_cents=90000, date=paid.issue_date, reference="DEMO-PAGO-001"),
                    Payment(invoice_id=partial.id, amount_cents=40000, date=today-timedelta(days=3), reference="DEMO-PAGO-002"),
                    Promise(client_id=clients[1].id, invoice_id=overdue.id, created_date=today, due_date=today+timedelta(days=5), amount_cents=100000, paid_cents=0, state="active"),
                    Promise(client_id=clients[2].id, invoice_id=old.id, created_date=today-timedelta(days=10), due_date=today-timedelta(days=2), amount_cents=80000, paid_cents=0, state="active"),
                    Reminder(client_id=clients[0].id, invoice_id=upcoming.id, scheduled_date=today+timedelta(days=2), note="Recordatorio de demostración", state="scheduled"),
                    Reminder(client_id=clients[1].id, invoice_id=overdue.id, scheduled_date=today+timedelta(days=1), note="Seguimiento simulado", state="scheduled")])
        db.flush(); evaluate(db, today); db.commit()
    print("Datos ficticios preparados en", DEMO)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Inicializar datos ficticios de la demo local")
    parser.add_argument("--reset", action="store_true", help="Restaurar únicamente la base demo identificada")
    seed(parser.parse_args().reset)
