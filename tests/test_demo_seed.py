import sqlite3

import pytest

from app import seed as demo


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
