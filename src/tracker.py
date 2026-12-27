"""
ISO/IEC 27001 Risk & Audit Tracker

Dieses Modul unterstützt die Aufgaben eines Informationssicherheitsmanagementsystems (ISMS):
1. Risikobewertung auf Basis von Eintrittswahrscheinlichkeit und Schadensausmaß.
2. Zuordnung von Risiken zu den Controls aus ISO/IEC 27001 Annex A.
3. Nachverfolgung von Audit-Feststellungen (Findings) und Korrekturmaßnahmen (CAPA) inkl. Fristenprüfung.
4. Erstellung eines strukturierten Markdown-Statusberichts für Fachbereiche und Management.
"""

import csv
from datetime import date, datetime
from pathlib import Path


def calculate_risk_score(likelihood: int, impact: int) -> int:
    """Berechnet den Risikowert (1–25) nach klassischer 5x5-Risikomatrix."""
    if not (1 <= likelihood <= 5 and 1 <= impact <= 5):
        raise ValueError("Likelihood and impact must be between 1 and 5.")
    return likelihood * impact


def classify_risk(score: int) -> str:
    """Ordnet den numerischen Risikowert einer Kritikalitätsstufe zu."""
    if score >= 16:
        return "CRITICAL"
    if score >= 10:
        return "HIGH"
    if score >= 5:
        return "MEDIUM"
    return "LOW"


def load_risks(csv_path: Path) -> list[dict]:
    """Liest das Risikoregister aus einer CSV-Datei ein und sortiert nach Risikowert (absteigend)."""
    risks = []
    with csv_path.open(mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            likelihood = int(row["likelihood"])
            impact = int(row["impact"])
            score = calculate_risk_score(likelihood, impact)
            row["risk_score"] = score
            row["severity"] = classify_risk(score)
            risks.append(row)
    return sorted(risks, key=lambda r: r["risk_score"], reverse=True)


def load_audit_findings(csv_path: Path, reference_date: date | None = None) -> list[dict]:
    """Liest Audit-Feststellungen ein und prüft, ob offene Korrekturmaßnahmen überfällig sind."""
    today = reference_date or date.today()
    findings = []
    with csv_path.open(mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            due = datetime.strptime(row["due_date"], "%Y-%m-%d").date()
            # Abgeschlossene Maßnahmen (CLOSED) gelten nicht mehr als überfällig
            row["is_overdue"] = row["status"] != "CLOSED" and due < today
            findings.append(row)
    return findings


def generate_isms_report(risks: list[dict], findings: list[dict]) -> str:
    """Erzeugt einen kompakten ISMS-Statusbericht im Markdown-Format."""
    open_high_risks = [
        r for r in risks if r["status"] != "MITIGATED" and r["severity"] in {"CRITICAL", "HIGH"}
    ]
    overdue_findings = [f for f in findings if f["is_overdue"]]

    lines = [
        "# ISMS Statusbericht (ISO/IEC 27001)",
        "",
        f"- **Gesamtzahl erfasster Risiken:** {len(risks)}",
        f"- **Offene hohe/kritische Risiken:** {len(open_high_risks)}",
        f"- **Überfällige Audit-Maßnahmen:** {len(overdue_findings)}",
        "",
        "## Risikobewertung (sortiert nach Risikowert)",
        "| ID | Asset | ISO Control | Score | Einstufung | Status | Verantwortlich |",
        "| :--- | :--- | :--- | :---: | :--- | :--- | :--- |",
    ]

    for r in risks:
        lines.append(
            f"| {r['risk_id']} | {r['asset']} | {r['iso_control']} | "
            f"{r['risk_score']} | {r['severity']} | {r['status']} | {r['owner']} |"
        )

    lines.extend([
        "",
        "## Audit-Nachverfolgung (Findings & Maßnahmen)",
        "| Finding ID | Audit | Control | Maßnahme | Frist | Status | Überfällig |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :---: |",
    ])

    for f in findings:
        overdue_flag = "JA" if f["is_overdue"] else "Nein"
        lines.append(
            f"| {f['finding_id']} | {f['audit_type']} | {f['iso_control']} | "
            f"{f['corrective_action']} | {f['due_date']} | {f['status']} | {overdue_flag} |"
        )

    return "\n".join(lines)


if __name__ == "__main__":
    # Pfade relativ zum Projektverzeichnis auflösen, damit das Skript von überall aus läuft
    base_dir = Path(__file__).resolve().parent.parent
    risk_list = load_risks(base_dir / "data" / "risks.csv")
    finding_list = load_audit_findings(base_dir / "data" / "audit_findings.csv")

    report_content = generate_isms_report(risk_list, finding_list)
    output_file = base_dir / "report.md"
    output_file.write_text(report_content, encoding="utf-8")

    print("ISMS-Bericht erfolgreich erstellt:\n")
    print(report_content)