# ISO/IEC 27001 Risk & Audit Tracker

Ein leichtgewichtiges Python-Tool zur strukturierten Bewertung von Informationssicherheitsrisiken, zur Zuordnung von ISO/IEC 27001 Annex-A-Controls sowie zur Nachverfolgung interner und externer Audit-Maßnahmen im Rahmen eines ISMS.

## Projektziel & Hintergrund

Im Informationssicherheitsmanagement (ISMS) nach **ISO/IEC 27001** müssen Sicherheitsrisiken regelmäßig bewertet und Feststellungen aus internen sowie externen Audits zuverlässig nachverfolgt werden. Dieses Projekt automatisiert die Auswertung von Risikoregistern und Maßnahmenlisten und erzeugt einen übersichtlichen Statusbericht für Fachbereiche und Management.

## Funktionen

- **Risikobewertung & Klassifizierung (`src/tracker.py`):** Berechnet Risikowerte auf Basis von Eintrittswahrscheinlichkeit und Schadensausmaß (`1–5`) und stuft Risiken automatisch in `LOW`, `MEDIUM`, `HIGH` und `CRITICAL` ein.
- **ISO/IEC 27001 Control-Mapping:** Verknüpft identifizierte Risiken und Audit-Abweichungen direkt mit den entsprechenden Maßnahmen aus Annex A (z. B. `A.5.15 Zugriffskontrolle`, `A.8.8 Schwachstellenmanagement`, `A.8.13 Datensicherung`).
- **Audit-Nachverfolgung (CAPA-Tracking):** Prüft offene Korrekturmaßnahmen anhand von Stichtagen und markiert überfällige Maßnahmen automatisch.
- **Automatisierter ISMS-Statusbericht:** Generiert einen strukturierten Markdown-Report mit Kennzahlen und priorisierten Handlungsfeldern.
- **Qualitätssicherung (`tests/test_tracker.py`):** Automatisierte Unit Tests mit `pytest` zur Absicherung der Bewertungs- und Fristenlogik.

## Ausführung & Tests

1. **Repository klonen:**
   ```bash
   git clone https://github.com
   cd iso27001-risk-audit-tracker
   ```
2. **ISMS-Bericht generieren (benötigt nur Python 3.10+ Standardbibliothek):**
   ```bash
   python src/tracker.py
   ```
3. **Unit Tests ausführen:**
   ```bash
   python -m pytest
   ```