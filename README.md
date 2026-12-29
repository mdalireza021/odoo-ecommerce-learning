# Odoo 19 E-commerce Learning Project

An e-commerce backend built step by step on Odoo 19 Community and PostgreSQL, to learn module development, the ORM, RPC, REST APIs and external integration.

## Requirements
- Odoo 19.0 source with a virtualenv (default location `~/Documents/odoo`, override with `ODOO_HOME`)
- PostgreSQL 17 with a role `odoo` that can create databases
- Python 3.12 (Odoo 19 supports 3.10 and later)

## Setup
```bash
cp odoo.conf.example odoo.conf
```
Replace the `/ABSOLUTE/PATH` values in `odoo.conf`, then create the database and install:
```bash
./scripts/odoo.sh -i ecommerce_core --with-demo --stop-after-init
```

## Run
```bash
./scripts/odoo.sh
```
Open http://127.0.0.1:8070. A new database has the login `admin` with password `admin`. Change it if anyone else can reach the machine.

## Documentation
| File | Content |
|---|---|
| [PROJECT_STATUS.md](PROJECT_STATUS.md) | Done, pending, next step |
| [LEARNING_ROADMAP.md](LEARNING_ROADMAP.md) | Phases and milestones |
| [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md) | Architecture and decisions |
| [DEVELOPMENT_GUIDELINES.md](DEVELOPMENT_GUIDELINES.md) | Conventions |
| [DATABASE_DESIGN.md](DATABASE_DESIGN.md) | Models and relationships |
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | REST API |
| [RPC_DOCUMENTATION.md](RPC_DOCUMENTATION.md) | RPC |
| [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md) | External applications |
| [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | Problems and fixes |
| [CHANGELOG.md](CHANGELOG.md) | History |
