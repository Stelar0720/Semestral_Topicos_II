import asyncio
import logging
from contextlib import asynccontextmanager, suppress
from datetime import date, timedelta
from pathlib import Path
from typing import Optional
from fastapi import Depends, FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import select, text, inspect
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from .database import Base, SessionLocal, engine, get_db
from .models import Alert, Client, Invoice, Payment, Policy, Promise, Reminder, ReminderEvent, RestrictionEvent, Product, InvoiceLine
from . import services as s

logger = logging.getLogger(__name__)

def evaluate_today():
    with SessionLocal() as db:
        if engine.dialect.name == "sqlite":
            db.execute(text("BEGIN IMMEDIATE"))
        s.evaluate(db, date.today())
        db.commit()

@asynccontextmanager
async def lifespan(_app):
    db_path = engine.url.database if engine.dialect.name == "sqlite" else None
    if db_path and db_path != ":memory:" and Path(db_path).is_symlink():
        raise RuntimeError("La base SQLite no puede ser un enlace simbólico; no se modifica el destino")
    existing_file = bool(db_path and db_path != ":memory:" and Path(db_path).exists())
    inspector = inspect(engine)
    if existing_file:
        if not inspector.has_table("demo_marker"):
            raise RuntimeError("Base existente sin marcador de demostración; no se modifica automáticamente")
        with engine.connect() as conn:
            try:
                marker = conn.execute(text("SELECT marker FROM demo_marker")).all()
            except Exception as exc:
                raise RuntimeError("Marcador de demostración inválido; no se modifica la base") from exc
        if marker != [("CobraTo fictional demo v1",)]:
            raise RuntimeError("Marcador de demostración inválido; no se modifica la base")
    if inspector.get_table_names() and not inspector.has_table("clients"):
        raise RuntimeError("Base no identificada o esquema incompleto; no se modifica automáticamente")
    if inspector.has_table("clients"):
        if not set(Base.metadata.tables).issubset(set(inspector.get_table_names())):
            raise RuntimeError("Esquema incompleto; no se modifica automáticamente")
        required = {"clients": {"manual_hold", "overdue_threshold_cents", "automatic_causes"}, "policy": {"overdue_threshold_cents"}, "alerts": {"description", "overdue_cents", "threshold_cents"}, "invoices": {"subtotal_cents", "tax_rate", "tax_cents"}}
        for table, columns in required.items():
            if not inspector.has_table(table) or not columns.issubset({col["name"] for col in inspector.get_columns(table)}):
                raise RuntimeError("Esquema anterior: conserve su base y restaure únicamente una demo marcada con python -m app.seed --reset; no se migran bases externas automáticamente")
    if db_path and db_path != ":memory:" and not existing_file:
        with engine.begin() as conn:
            conn.execute(text("CREATE TABLE demo_marker (marker TEXT NOT NULL)"))
            conn.execute(text("INSERT INTO demo_marker (marker) VALUES ('CobraTo fictional demo v1')"))
    Base.metadata.create_all(engine)
    evaluate_today()
    async def refresh_on_day_change():
        evaluated_day = date.today()
        while True:
            await asyncio.sleep(30)
            if date.today() != evaluated_day:
                try:
                    evaluate_today()
                    evaluated_day = date.today()
                except Exception:
                    logger.exception("No se pudo actualizar la cartera; se reintentará")
    task = asyncio.create_task(refresh_on_day_change())
    try:
        yield
    finally:
        task.cancel()
        with suppress(asyncio.CancelledError):
            await task

app = FastAPI(title="CobraTo", lifespan=lifespan)

class ClientInput(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    email: str = Field(default="", max_length=160)
    phone: str = Field(default="", max_length=50)
    payment_term: int = 30
    overdue_threshold_cents: Optional[int] = Field(default=None, gt=0, le=100000000000)
    @field_validator("name")
    @classmethod
    def name_not_blank(cls, value):
        if not value.strip(): raise ValueError("Nombre obligatorio")
        return value.strip()
    @field_validator("payment_term")
    @classmethod
    def allowed_term(cls, value):
        if value not in (0, 15, 30, 45, 60): raise ValueError("Condición de pago inválida")
        return value

class ProductInput(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    reference: str = Field(default="", max_length=100)
    kind: str
    cost_cents: Optional[int] = Field(default=None, ge=0, le=100000000000, strict=True)
    price_cents: int = Field(ge=0, le=100000000000, strict=True)
    description: str = Field(default="", max_length=2000)
    active: bool = True
    @field_validator("kind")
    @classmethod
    def valid_kind(cls, v):
        if v not in ("good", "service"): raise ValueError("Tipo inválido")
        return v
    @field_validator("name")
    @classmethod
    def valid_name(cls, v):
        if not v.strip(): raise ValueError("Nombre obligatorio")
        return v.strip()

class LineInput(BaseModel):
    product_id: int
    description: str = Field(min_length=1, max_length=2000)
    quantity: int = Field(gt=0, le=1000000, strict=True)
    unit_price_cents: int = Field(ge=0, le=100000000000, strict=True)
    @field_validator("description")
    @classmethod
    def description_not_blank(cls, value):
        if not value.strip(): raise ValueError("Descripción obligatoria")
        return value.strip()

class InvoiceInput(BaseModel):
    client_id: int
    number: str = Field(min_length=1, max_length=80)
    issue_date: date
    total_cents: Optional[int] = Field(default=None, gt=0, le=100000000000)
    lines: list[LineInput] = []
    tax_rate: int = 0
    @field_validator("number")
    @classmethod
    def number_not_blank(cls, value):
        if not value.strip(): raise ValueError("Número obligatorio")
        return value.strip()

class PaymentInput(BaseModel):
    amount_cents: int = Field(gt=0)
    date: date
    reference: str = Field(min_length=1, max_length=120)
    @field_validator("reference")
    @classmethod
    def reference_not_blank(cls, value):
        if not value.strip(): raise ValueError("Referencia obligatoria")
        return value.strip()

class PromiseInput(BaseModel):
    client_id: int
    invoice_id: Optional[int] = None
    due_date: date
    amount_cents: int = Field(gt=0)

class ReminderInput(BaseModel):
    client_id: int
    invoice_id: Optional[int] = None
    scheduled_date: date
    note: str = Field(default="", max_length=2000)

class PolicyInput(BaseModel):
    grace_days: int = Field(ge=0, le=365)
    critical_days: int = Field(ge=1, le=3650)
    block_days: int = Field(ge=1, le=3650)
    lift_days: int = Field(ge=0, le=3650)
    preventive_days: int = Field(ge=0, le=365)
    overdue_threshold_cents: int = Field(default=1000000, gt=0, le=100000000000)

class ReasonInput(BaseModel):
    reason: str = Field(min_length=1, max_length=1000)
    @field_validator("reason")
    @classmethod
    def reason_not_blank(cls, value):
        if not value.strip(): raise ValueError("Motivo obligatorio")
        return value.strip()

def get_or_404(db, model, ident):
    obj = db.get(model, ident)
    if obj is None: raise HTTPException(404, "Registro no encontrado")
    return obj

def check_relation(db, client_id, invoice_id):
    get_or_404(db, Client, client_id)
    if invoice_id is not None:
        inv = get_or_404(db, Invoice, invoice_id)
        if inv.client_id != client_id: raise HTTPException(422, "La factura no pertenece al cliente")
        return inv
    return None

def save(db):
    try: db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Registro duplicado o restricción de datos")

@app.get("/api/dashboard")
def dashboard(as_of: Optional[date] = None, db: Session = Depends(get_db)):
    today = date.today()
    if as_of is not None and as_of != today:
        raise HTTPException(422, "Solo se admite la fecha actual; la consulta histórica no está disponible")
    result = s.dashboard(db, today)
    db.commit()
    return result

@app.get("/api/clients")
def clients(db: Session = Depends(get_db)):
    result = [s.client_dict(c, s.policy(db), date.today()) for c in db.scalars(select(Client).order_by(Client.name))]
    db.commit()
    return result

@app.post("/api/clients", status_code=201)
def create_client(data: ClientInput, db: Session = Depends(get_db)):
    client = Client(**data.model_dump())
    db.add(client)
    db.flush()
    result = s.client_dict(client, s.policy(db), date.today())
    save(db)
    return result

@app.put("/api/clients/{client_id}")
def update_client(client_id: int, data: ClientInput, db: Session = Depends(get_db)):
    client = get_or_404(db, Client, client_id)
    for key, value in data.model_dump().items(): setattr(client, key, value)
    s.evaluate(db, date.today())
    result = s.client_dict(client, s.policy(db), date.today())
    save(db)
    return result

@app.get("/api/clients/{client_id}")
def client_detail(client_id: int, db: Session = Depends(get_db)):
    client = get_or_404(db, Client, client_id)
    result = s.client_dict(client, s.policy(db), date.today())
    result["invoices"] = [s.invoice_dict(i, date.today()) for i in client.invoices]
    result["payments"] = [{"id": p.id, "invoice_id": p.invoice_id, "amount_cents": p.amount_cents, "date": p.date, "reference": p.reference} for i in client.invoices for p in i.payments]
    result["restriction_history"] = [{"id": e.id, "date": e.date, "action": e.action, "reason": e.reason} for e in db.scalars(select(RestrictionEvent).where(RestrictionEvent.client_id == client_id).order_by(RestrictionEvent.id.desc()))]
    db.commit()
    return result

def product_dict(p):
    return {key: getattr(p, key) for key in ("id", "name", "reference", "kind", "cost_cents", "price_cents", "description", "active")}

@app.get("/api/products")
def products(db: Session = Depends(get_db)):
    return [product_dict(p) for p in db.scalars(select(Product).order_by(Product.name))]

@app.post("/api/products", status_code=201)
def create_product(data: ProductInput, db: Session = Depends(get_db)):
    p = Product(**data.model_dump()); db.add(p); db.flush(); result = product_dict(p); save(db); return result

@app.get("/api/products/{product_id}")
def product_detail(product_id: int, db: Session = Depends(get_db)):
    return product_dict(get_or_404(db, Product, product_id))

@app.put("/api/products/{product_id}")
def update_product(product_id: int, data: ProductInput, db: Session = Depends(get_db)):
    p = get_or_404(db, Product, product_id)
    for k, v in data.model_dump().items(): setattr(p, k, v)
    save(db); return product_dict(p)

@app.get("/api/invoices")
def invoices(db: Session = Depends(get_db)):
    return [s.invoice_dict(i, date.today()) for i in db.scalars(select(Invoice).order_by(Invoice.id.desc()))]

@app.get("/api/invoices/{invoice_id}")
def invoice_detail(invoice_id: int, db: Session = Depends(get_db)):
    inv = get_or_404(db, Invoice, invoice_id)
    result = s.invoice_dict(inv, date.today())
    result.update(subtotal_cents=inv.subtotal_cents, tax_rate=inv.tax_rate, tax_cents=inv.tax_cents, lines=[{k:getattr(line,k) for k in ("product_id", "description", "quantity", "unit_price_cents", "amount_cents")} for line in db.scalars(select(InvoiceLine).where(InvoiceLine.invoice_id == invoice_id))])
    return result

@app.post("/api/invoices", status_code=201)
def create_invoice(data: InvoiceInput, db: Session = Depends(get_db)):
    if engine.dialect.name == "sqlite": db.execute(text("BEGIN IMMEDIATE"))
    client = get_or_404(db, Client, data.client_id)
    if client.restricted: raise HTTPException(409, "Cliente con crédito restringido")
    if data.tax_rate not in (0, 7): raise HTTPException(422, "ITBMS inválido")
    if data.lines:
        for line in data.lines:
            product = get_or_404(db, Product, line.product_id)
            if not product.active: raise HTTPException(422, "Producto archivado")
        subtotal = sum(line.quantity * line.unit_price_cents for line in data.lines)
        tax = (subtotal * data.tax_rate + 50) // 100
        total = subtotal + tax
        if total <= 0 or total > 100000000000: raise HTTPException(422, "Total inválido")
    else:
        if data.total_cents is None or data.tax_rate: raise HTTPException(422, "Importe manual obligatorio")
        subtotal, tax, total = None, 0, data.total_cents
    inv = Invoice(client_id=data.client_id, number=data.number, issue_date=data.issue_date, total_cents=total, subtotal_cents=subtotal, tax_rate=data.tax_rate, tax_cents=tax, due_date=data.issue_date + timedelta(days=client.payment_term))
    db.add(inv)
    try: db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Número de factura duplicado")
    for line in data.lines:
        db.add(InvoiceLine(invoice_id=inv.id, product_id=line.product_id, description=line.description, quantity=line.quantity, unit_price_cents=line.unit_price_cents, amount_cents=line.quantity * line.unit_price_cents))
    s.evaluate(db, date.today())
    result = s.invoice_dict(inv, date.today())
    save(db)
    return result

@app.post("/api/invoices/{invoice_id}/payments", status_code=201)
def create_payment(invoice_id: int, data: PaymentInput, db: Session = Depends(get_db)):
    # Reserve the SQLite write lock before reading balance; competing payments serialize.
    if engine.dialect.name == "sqlite": db.execute(text("BEGIN IMMEDIATE"))
    inv = get_or_404(db, Invoice, invoice_id)
    if data.date < inv.issue_date: raise HTTPException(422, "Fecha anterior a emisión")
    if data.date > date.today(): raise HTTPException(422, "La fecha del pago no puede ser futura")
    if data.amount_cents > s.balance(inv): raise HTTPException(409, "El pago supera el saldo pendiente")
    payment = Payment(invoice_id=invoice_id, **data.model_dump())
    db.add(payment)
    try: db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Referencia de pago duplicada")
    # Each payment contributes to at most one eligible commitment. A specific
    # invoice promise takes priority over a general client promise; any excess
    # does not roll over to another promise.
    eligible = (Promise.state == "active", Promise.created_date <= data.date, Promise.due_date >= data.date)
    promise = db.scalar(select(Promise).where(Promise.invoice_id == invoice_id, *eligible).order_by(Promise.id))
    if not promise:
        promise = db.scalar(select(Promise).where(Promise.client_id == inv.client_id, Promise.invoice_id.is_(None), *eligible).order_by(Promise.id))
    if promise:
        promise.paid_cents += min(data.amount_cents, promise.amount_cents - promise.paid_cents)
    db.expire(inv, ["payments"])
    s.evaluate(db, date.today())
    result = {"id": payment.id, "invoice_id": invoice_id, "amount_cents": payment.amount_cents, "date": payment.date, "reference": payment.reference, "balance_cents": s.balance(inv)}
    save(db)
    return result

@app.get("/api/promises")
def promises(db: Session = Depends(get_db)):
    return [s.promise_dict(x) for x in db.scalars(select(Promise).order_by(Promise.id.desc()))]

@app.post("/api/promises", status_code=201)
def create_promise(data: PromiseInput, db: Session = Depends(get_db)):
    inv = check_relation(db, data.client_id, data.invoice_id)
    if data.due_date < date.today(): raise HTTPException(422, "La fecha del compromiso ya pasó")
    if inv and data.amount_cents > s.balance(inv): raise HTTPException(422, "La promesa supera el saldo")
    if inv and db.scalar(select(Promise).where(Promise.invoice_id == inv.id, Promise.state == "active")):
        raise HTTPException(409, "Ya existe una promesa activa para esta factura")
    if not inv and db.scalar(select(Promise).where(Promise.client_id == data.client_id, Promise.invoice_id.is_(None), Promise.state == "active")):
        raise HTTPException(409, "Ya existe una promesa activa general para este cliente")
    row = Promise(**data.model_dump(), created_date=date.today(), paid_cents=0, state="active")
    db.add(row); db.flush(); result = s.promise_dict(row); save(db)
    return result

@app.get("/api/reminders")
def reminders(db: Session = Depends(get_db)):
    return [s.reminder_dict(x) for x in db.scalars(select(Reminder).order_by(Reminder.id.desc()))]

@app.post("/api/reminders", status_code=201)
def create_reminder(data: ReminderInput, db: Session = Depends(get_db)):
    check_relation(db, data.client_id, data.invoice_id)
    row = Reminder(**data.model_dump(), state="scheduled")
    db.add(row); db.flush()
    db.add(ReminderEvent(reminder_id=row.id, date=date.today(), note="Recordatorio creado; notificación simulada"))
    result = s.reminder_dict(row); save(db)
    return result

@app.post("/api/reminders/{reminder_id}/simulate")
def simulate_reminder(reminder_id: int, db: Session = Depends(get_db)):
    row = get_or_404(db, Reminder, reminder_id)
    row.state = "simulated"
    db.add(ReminderEvent(reminder_id=row.id, date=date.today(), note="Notificación simulada; no se envió correo"))
    save(db)
    return s.reminder_dict(row)

@app.get("/api/reminders/{reminder_id}/history")
def reminder_history(reminder_id: int, db: Session = Depends(get_db)):
    get_or_404(db, Reminder, reminder_id)
    return [{"id": e.id, "date": e.date, "note": e.note} for e in db.scalars(select(ReminderEvent).where(ReminderEvent.reminder_id == reminder_id))]

@app.get("/api/alerts")
def alerts(db: Session = Depends(get_db)):
    return [s.alert_dict(a) for a in db.scalars(select(Alert).order_by(Alert.id.desc()))]

@app.get("/api/policy")
def get_policy(db: Session = Depends(get_db)):
    p = s.policy(db)
    result = {key: getattr(p, key) for key in PolicyInput.model_fields}
    save(db)
    return result

@app.put("/api/policy")
def update_policy(data: PolicyInput, db: Session = Depends(get_db)):
    if data.lift_days >= data.block_days: raise HTTPException(422, "El umbral de levantamiento debe ser menor que el de bloqueo")
    p = s.policy(db)
    for key, value in data.model_dump().items(): setattr(p, key, value)
    s.evaluate(db, date.today())
    save(db)
    return data.model_dump()

@app.post("/api/evaluate")
def evaluate(db: Session = Depends(get_db)):
    if engine.dialect.name == "sqlite": db.execute(text("BEGIN IMMEDIATE"))
    s.evaluate(db, date.today()); save(db)
    return {"status": "ok"}

@app.post("/api/clients/{client_id}/restriction")
def restrict(client_id: int, data: ReasonInput, db: Session = Depends(get_db)):
    c = get_or_404(db, Client, client_id)
    latest = db.scalar(select(RestrictionEvent).where(RestrictionEvent.client_id == c.id).order_by(RestrictionEvent.id.desc()).limit(1))
    if not c.manual_hold:
        c.restricted = True
        c.manual_hold = True
        db.add(RestrictionEvent(client_id=c.id, date=date.today(), action="manual_blocked", reason=data.reason))
    save(db)
    return {"restricted": c.restricted}

@app.post("/api/clients/{client_id}/lift")
def lift(client_id: int, data: ReasonInput, db: Session = Depends(get_db)):
    c = get_or_404(db, Client, client_id)
    p = s.policy(db)
    summary = s.client_dict(c, p, date.today())
    if s.max_days(c, date.today()) > p.lift_days or summary["overdue_cents"] >= summary["effective_threshold_cents"]: raise HTTPException(409, "La política no permite levantar la restricción")
    if c.restricted:
        c.restricted = False
        c.manual_hold = False
        db.add(RestrictionEvent(client_id=c.id, date=date.today(), action="lifted", reason=data.reason))
    save(db)
    return {"restricted": c.restricted}

static = Path(__file__).parent / "static"
if static.exists(): app.mount("/", StaticFiles(directory=static, html=True), name="static")
