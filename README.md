# 🛠️ Equipment Inspection Checklist

Command-line interface (CLI) system to manage safety inspections for port equipment (RTG and Reach Stacker): inspector login, item-by-item checklist, inspection history, and equipment release/block.

This project was born from my practical experience as a crane operator at a port terminal, where safety inspections are part of the daily routine. The goal was to recreate this process as a real application, with a database and user authentication.

## Features

- **Login with authentication:** each inspector has a name and registration number; the password (registration number) is stored as a hash, never in plain text. 3 attempts before access block.
- **Structured checklist:** iterates through 8 verification items (tires, cables, horn, cameras, emergency buttons, glass, oil, water), recording status (OK/Issue) and observations when there is a problem.
- **Equipment validation:** only accepts pre-registered equipment numbers (RTG-01 to RTG-08, RS-01 to RS-04), preventing typos.
- **Final result controlled by the inspector:** Released or Blocked — the decision is always manual, never automatic, reflecting the real safety process.
- **Inspection history:** query with optional filter by equipment.

## Technologies

- Python 3 (no external dependencies)
- SQLite (local database via the standard library `sqlite3` module)
- `hashlib` (password hashing, standard library)

## Project Structure

```text
equipment-inspection-checklist-agent-QA/
├── main.py            # Terminal menu, login, and interaction screens
├── operations.py      # Business logic (login, register inspection, list...)
├── database.py        # SQLite connection and table creation
├── test_operations.py # Automated tests for the QA Agent
├── qa_agent/          # The QA Agent source code
├── .qa/               # QA Agent memory (baseline, history)
├── .github/           # CI/CD workflow for GitHub Actions
└── README.md
```

## Data Model

Three related tables

- `inspectors` — name and registration hash of those who can log into the system.
- `inspections` — general data of each inspection (machine_type, equipment_number, maintenance_inspector, datetime, final_result).
- `inspection_items` — each checklist item (item_name, status, observation), linked to the corresponding inspection by foreign key (`inspection_id`).

## How to Run

No dependencies to install — just Python 3.

```bash
git clone https://github.com/FabianoSeara/equipment-inspection-checklist.git
cd equipment-inspection-checklist
python main.py
```

The database (`inspections.db`) is created automatically on the first run.

### Registering an inspector

There is no inspector registration screen yet, so add one before logging in for the first time (the registration number is used as the password and stored as a hash):

```bash
python -c "import database, operations; database.create_inspectors_table(); operations.register_inspector('Fabiano', '22')"
```

Then log in with name `Fabiano` and registration number `22`.

## Next Steps

- [ ] Also validate the machine type (RTG/RS) against a fixed list
- [ ] Display checklist items on the listing screen, not just the summary
- [ ] Screen to register new inspectors directly from the menu
- [ ] Export inspection reports to PDF or CSV

---

Project developed by [Fabiano Seára](https://github.com/FabianoSeara) as part of my portfolio for transitioning to a software development career, with AI (Claude) assistance in the learning process.
