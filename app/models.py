from datetime import date
from sqlalchemy import Boolean, CheckConstraint, Date, ForeignKey, Index, Integer, String, Text, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base

class Client(Base):
    __tablename__ = "clients"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(160))
    email: Mapped[str] = mapped_column(String(160), default="")
    phone: Mapped[str] = mapped_column(String(50), default="")
    payment_term: Mapped[int] = mapped_column(Integer, default=30)
    restricted: Mapped[bool] = mapped_column(Boolean, default=False)
    manual_hold: Mapped[bool] = mapped_column(Boolean, default=False)
    overdue_threshold_cents: Mapped[int | None] = mapped_column(Integer, nullable=True)
    automatic_causes: Mapped[str] = mapped_column(String(100), default="")
    invoices: Mapped[list["Invoice"]] = relationship(back_populates="client")
    __table_args__ = (CheckConstraint("payment_term IN (0,15,30,45,60)"),)

class Invoice(Base):
    __tablename__ = "invoices"
    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), index=True)
    number: Mapped[str] = mapped_column(String(80), unique=True)
    issue_date: Mapped[date] = mapped_column(Date)
    due_date: Mapped[date] = mapped_column(Date)
    total_cents: Mapped[int] = mapped_column(Integer)
    subtotal_cents: Mapped[int | None] = mapped_column(Integer, nullable=True)
    tax_rate: Mapped[int] = mapped_column(Integer, default=0, server_default="0")
    tax_cents: Mapped[int] = mapped_column(Integer, default=0, server_default="0")
    client: Mapped[Client] = relationship(back_populates="invoices")
    payments: Mapped[list["Payment"]] = relationship(back_populates="invoice")
    __table_args__ = (CheckConstraint("total_cents > 0"),)

class Payment(Base):
    __tablename__ = "payments"
    id: Mapped[int] = mapped_column(primary_key=True)
    invoice_id: Mapped[int] = mapped_column(ForeignKey("invoices.id"), index=True)
    amount_cents: Mapped[int] = mapped_column(Integer)
    date: Mapped[date] = mapped_column(Date)
    reference: Mapped[str] = mapped_column(String(120), unique=True)
    invoice: Mapped[Invoice] = relationship(back_populates="payments")
    __table_args__ = (CheckConstraint("amount_cents > 0"),)

class Promise(Base):
    __tablename__ = "promises"
    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))
    invoice_id: Mapped[int | None] = mapped_column(ForeignKey("invoices.id"), nullable=True)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)
    due_date: Mapped[date] = mapped_column(Date)
    amount_cents: Mapped[int] = mapped_column(Integer)
    paid_cents: Mapped[int] = mapped_column(Integer, default=0)
    state: Mapped[str] = mapped_column(String(20), default="active")
    __table_args__ = (CheckConstraint("amount_cents > 0"),)

class Reminder(Base):
    __tablename__ = "reminders"
    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))
    invoice_id: Mapped[int | None] = mapped_column(ForeignKey("invoices.id"), nullable=True)
    scheduled_date: Mapped[date] = mapped_column(Date)
    note: Mapped[str] = mapped_column(Text, default="")
    state: Mapped[str] = mapped_column(String(20), default="scheduled")

class ReminderEvent(Base):
    __tablename__ = "reminder_events"
    id: Mapped[int] = mapped_column(primary_key=True)
    reminder_id: Mapped[int] = mapped_column(ForeignKey("reminders.id"))
    date: Mapped[date] = mapped_column(Date, default=date.today)
    note: Mapped[str] = mapped_column(Text)

class Alert(Base):
    __tablename__ = "alerts"
    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))
    invoice_id: Mapped[int | None] = mapped_column(ForeignKey("invoices.id"), nullable=True)
    kind: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(Text, default="")
    overdue_cents: Mapped[int | None] = mapped_column(Integer, nullable=True)
    threshold_cents: Mapped[int | None] = mapped_column(Integer, nullable=True)
    severity: Mapped[str] = mapped_column(String(20))
    state: Mapped[str] = mapped_column(String(20), default="active")
    created_date: Mapped[date] = mapped_column(Date, default=date.today)
    __table_args__ = (UniqueConstraint("invoice_id", "kind"), Index("uq_client_alert_kind", "client_id", "kind", unique=True, sqlite_where=text("invoice_id IS NULL")),)

class RestrictionEvent(Base):
    __tablename__ = "restriction_events"
    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))
    date: Mapped[date] = mapped_column(Date, default=date.today)
    action: Mapped[str] = mapped_column(String(20))
    reason: Mapped[str] = mapped_column(Text)

class Policy(Base):
    __tablename__ = "policy"
    id: Mapped[int] = mapped_column(primary_key=True, default=1)
    grace_days: Mapped[int] = mapped_column(Integer, default=0)
    critical_days: Mapped[int] = mapped_column(Integer, default=60)
    block_days: Mapped[int] = mapped_column(Integer, default=30)
    lift_days: Mapped[int] = mapped_column(Integer, default=29)
    preventive_days: Mapped[int] = mapped_column(Integer, default=7)
    overdue_threshold_cents: Mapped[int] = mapped_column(Integer, default=1000000)

class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(160))
    reference: Mapped[str] = mapped_column(String(100), default="")
    kind: Mapped[str] = mapped_column(String(20))
    cost_cents: Mapped[int | None] = mapped_column(Integer, nullable=True)
    price_cents: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text, default="")
    active: Mapped[bool] = mapped_column(Boolean, default=True)

class InvoiceLine(Base):
    __tablename__ = "invoice_lines"
    id: Mapped[int] = mapped_column(primary_key=True)
    invoice_id: Mapped[int] = mapped_column(ForeignKey("invoices.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    description: Mapped[str] = mapped_column(Text)
    quantity: Mapped[int] = mapped_column(Integer)
    unit_price_cents: Mapped[int] = mapped_column(Integer)
    amount_cents: Mapped[int] = mapped_column(Integer)
