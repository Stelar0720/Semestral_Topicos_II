"""Deterministic receivables rules. Amounts are integer cents."""
from datetime import date, timedelta
from sqlalchemy import select
from sqlalchemy.orm import Session
from .models import Alert, Client, Invoice, Payment, Policy, Promise, Reminder, RestrictionEvent

def policy(db: Session) -> Policy:
    p = db.get(Policy, 1)
    if p is None:
        p = Policy(id=1, grace_days=0, critical_days=60, block_days=30, lift_days=29, preventive_days=7)
        db.add(p)
        db.flush()
    return p

def balance(invoice: Invoice) -> int:
    return invoice.total_cents - sum(p.amount_cents for p in invoice.payments)

def days_overdue(invoice: Invoice, today: date) -> int:
    return max(0, (today - invoice.due_date).days) if balance(invoice) > 0 else 0

def bucket(days: int) -> str:
    if days <= 0: return "current"
    if days <= 7: return "d1_7"
    if days <= 15: return "d8_15"
    if days <= 30: return "d16_30"
    if days <= 60: return "d31_60"
    return "over_60"

def invoice_dict(inv: Invoice, today: date) -> dict:
    pending = balance(inv)
    days = days_overdue(inv, today)
    return {"id": inv.id, "client_id": inv.client_id, "client_name": inv.client.name,
            "number": inv.number, "issue_date": inv.issue_date, "due_date": inv.due_date,
            "total_cents": inv.total_cents, "paid_cents": inv.total_cents - pending,
            "balance_cents": pending, "days_overdue": days,
            "status": "paid" if pending == 0 else "overdue" if days else "pending"}

def client_dict(client: Client, p: Policy, today: date) -> dict:
    overdue = sum(balance(i) for i in client.invoices if days_overdue(i, today) > p.grace_days)
    causes = (["antiguedad"] if max_days(client, today) >= p.block_days else []) + (["saldo_vencido"] if overdue >= (client.overdue_threshold_cents if client.overdue_threshold_cents is not None else p.overdue_threshold_cents) else []) + (["manual"] if client.manual_hold else [])
    return {"id": client.id, "name": client.name, "email": client.email, "phone": client.phone,
            "overdue_threshold_cents": client.overdue_threshold_cents, "effective_threshold_cents": client.overdue_threshold_cents if client.overdue_threshold_cents is not None else p.overdue_threshold_cents, "restriction_causes": causes,
            "payment_term": client.payment_term, "restricted": client.restricted,
            "pending_cents": sum(balance(i) for i in client.invoices), "overdue_cents": overdue,
            "delinquent": overdue > 0}

def alert_dict(a: Alert) -> dict:
    return {"id": a.id, "client_id": a.client_id, "invoice_id": a.invoice_id,
            "kind": a.kind, "severity": a.severity, "state": a.state, "created_date": a.created_date, "description": a.description, "overdue_cents": a.overdue_cents, "threshold_cents": a.threshold_cents}

def reminder_dict(r: Reminder) -> dict:
    return {"id": r.id, "client_id": r.client_id, "invoice_id": r.invoice_id,
            "scheduled_date": r.scheduled_date, "note": r.note, "state": r.state}

def promise_dict(r: Promise) -> dict:
    return {"id": r.id, "client_id": r.client_id, "invoice_id": r.invoice_id,
            "created_date": r.created_date, "due_date": r.due_date,
            "amount_cents": r.amount_cents, "paid_cents": r.paid_cents, "state": r.state}

def max_days(client: Client, today: date) -> int:
    return max((days_overdue(inv, today) for inv in client.invoices), default=0)

def evaluate(db: Session, today: date) -> None:
    """Idempotently maintain overdue alerts and policy-controlled restriction history."""
    p = policy(db)
    for inv in db.scalars(select(Invoice)).all():
        days = days_overdue(inv, today)
        alert = db.scalar(select(Alert).where(Alert.invoice_id == inv.id, Alert.kind == "overdue"))
        if days > p.grace_days:
            if not alert:
                alert = Alert(client_id=inv.client_id, invoice_id=inv.id, kind="overdue", created_date=today, state="active", severity="high")
                db.add(alert)
            alert.state = "active"
            alert.severity = "critical" if days >= p.critical_days else "high"
        elif alert:
            alert.state = "resolved"
        until_due = (inv.due_date - today).days
        approaching = db.scalar(select(Alert).where(Alert.invoice_id == inv.id, Alert.kind == "approaching_due"))
        if balance(inv) > 0 and 0 <= until_due <= p.preventive_days:
            if not approaching:
                approaching = Alert(client_id=inv.client_id, invoice_id=inv.id, kind="approaching_due", created_date=today, state="active", severity="low")
                db.add(approaching)
            approaching.state = "active"
            approaching.severity = "medium" if until_due <= 3 else "low"
        elif approaching:
            approaching.state = "resolved"
    for client in db.scalars(select(Client)).all():
        days = max_days(client, today)
        overdue = sum(balance(i) for i in client.invoices if days_overdue(i, today) > p.grace_days)
        threshold = client.overdue_threshold_cents if client.overdue_threshold_cents is not None else p.overdue_threshold_cents
        causes = (["antiguedad"] if days >= p.block_days else []) + (["saldo_vencido"] if overdue >= threshold else [])
        reason = ", ".join(causes)
        alert = db.scalar(select(Alert).where(Alert.client_id == client.id, Alert.invoice_id.is_(None), Alert.kind == "high_overdue_balance"))
        if overdue >= threshold:
            if not alert:
                alert = Alert(client_id=client.id, invoice_id=None, kind="high_overdue_balance", created_date=today, state="active", severity="high")
                db.add(alert)
            alert.state = "active"
            alert.description = "Umbral de saldo vencido alcanzado"
            alert.overdue_cents, alert.threshold_cents = overdue, threshold
        elif alert:
            alert.state = "resolved"
        if causes and not client.restricted:
            client.restricted = True
            db.add(RestrictionEvent(client_id=client.id, date=today, action="blocked", reason=f"Política: {reason}"))
        elif causes and reason != (client.automatic_causes or ""):
            db.add(RestrictionEvent(client_id=client.id, date=today, action="causes_changed", reason=f"Política: {reason}"))
        elif client.restricted and not causes and not client.manual_hold and days <= p.lift_days:
            client.restricted = False
            db.add(RestrictionEvent(client_id=client.id, date=today, action="lifted", reason=f"Política: {days} días de atraso"))
        elif client.restricted and not causes and client.automatic_causes:
            db.add(RestrictionEvent(client_id=client.id, date=today, action="causes_changed", reason="Sin causas automáticas vigentes"))
        client.automatic_causes = reason
    for promise in db.scalars(select(Promise).where(Promise.state == "active")).all():
        if promise.paid_cents >= promise.amount_cents:
            promise.state = "fulfilled"
        elif promise.due_date < today:
            promise.state = "breached"
    db.flush()

def dashboard(db: Session, today: date) -> dict:
    p = policy(db)
    invoices = db.scalars(select(Invoice)).all()
    clients = db.scalars(select(Client)).all()
    aging = {k: 0 for k in ("current", "d1_7", "d8_15", "d16_30", "d31_60", "over_60")}
    for inv in invoices:
        aging[bucket(days_overdue(inv, today))] += balance(inv)
    clients_data = [client_dict(c, p, today) for c in clients]
    return {"total_pending_cents": sum(balance(i) for i in invoices),
            "total_overdue_cents": sum(balance(i) for i in invoices if days_overdue(i, today) > p.grace_days),
            "due_soon_count": sum(1 for i in invoices if balance(i) > 0 and today <= i.due_date <= today + timedelta(days=p.preventive_days)),
            "delinquent_clients": sum(1 for c in clients_data if c["delinquent"]),
            "active_promises": len(db.scalars(select(Promise).where(Promise.state == "active")).all()),
            "aging": aging,
            "priority_clients": sorted((c for c in clients_data if c["delinquent"]), key=lambda c: c["overdue_cents"], reverse=True)[:5],
            "alerts": [alert_dict(a) for a in db.scalars(select(Alert).where(Alert.state == "active").order_by(Alert.id.desc()).limit(5))],
            "recent_reminders": [reminder_dict(r) for r in db.scalars(select(Reminder).where(Reminder.state == "scheduled").order_by(Reminder.scheduled_date).limit(5))]}
