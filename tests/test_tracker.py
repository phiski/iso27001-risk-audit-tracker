"""
Automatisierte Unit Tests für den ISO/IEC 27001 Risk & Audit Tracker.
Prüft Risikoberechnung, Schwellenwerte und die Fristenüberwachung von Audit-Findings.
"""

from datetime import date
from pathlib import Path
import pytest
from src.tracker import calculate_risk_score, classify_risk, load_audit_findings


def test_calculate_risk_score():
    """Prüft die korrekte Multiplikation von Wahrscheinlichkeit und Schadensausmaß."""
    assert calculate_risk_score(4, 5) == 20
    assert calculate_risk_score(1, 2) == 2


def test_calculate_risk_score_invalid():
    """Stellt sicher, dass Werte außerhalb der 1–5-Skala abgewiesen werden."""
    with pytest.raises(ValueError):
        calculate_risk_score(0, 5)
    with pytest.raises(ValueError):
        calculate_risk_score(3, 6)


def test_classify_risk():
    """Prüft die korrekte Einstufung in LOW, MEDIUM, HIGH und CRITICAL."""
    assert classify_risk(20) == "CRITICAL"
    assert classify_risk(12) == "HIGH"
    assert classify_risk(6) == "MEDIUM"
    assert classify_risk(3) == "LOW"


def test_overdue_audit_finding(tmp_path: Path):
    """Prüft, ob nur offene Maßnahmen nach Ablauf der Frist als überfällig markiert werden."""
    csv_file = tmp_path / "findings.csv"
    csv_file.write_text(
        "finding_id,audit_type,iso_control,description,corrective_action,due_date,status\n"
        "AUD-1,Internes Audit,A.5.15,Test,MFA aktivieren,2026-12-01,OPEN\n"
        "AUD-2,Internes Audit,A.8.8,Test 2,Patch einspielen,2026-12-01,CLOSED\n",
        encoding="utf-8",
    )

    findings = load_audit_findings(csv_file, reference_date=date(2026, 12, 27))
    assert findings[0]["is_overdue"] is True
    assert findings[1]["is_overdue"] is False