# 00: Project initialization

## What was done
1. Inspected the environment: Odoo 19.0, PostgreSQL 17.12, Python 3.12.
2. Created `odoo.conf` for this project, pointing to the Odoo core addons and `./addons`.
3. Wrote `ecommerce_core`.
4. Installed it into a new database and ran its tests.

## What happens on install
1. Odoo scans `addons_path` for folders with a manifest.
2. It resolves `depends` and installs dependencies first.
3. It imports the module's Python code.
4. It loads the `data` files in order, creating database rows.
5. It records each XML id in `ir_model_data`, so an upgrade updates the same row.

## Key files
- `__manifest__.py`: identity, dependencies, data files.
- `security/ecommerce_security.xml`: privilege and two groups. `(4, id)` means "add this link".
- `views/ecommerce_menus.xml`: two menus, the second reusing an existing window action.
- `tests/test_security.py`: `TransactionCase` rolls back after each test.

## Exercise
1. In `addons/ecommerce_core/__manifest__.py`, change `version` to `19.0.1.0.1` and `summary` to your own text.
2. Stop the server.
3. Upgrade:
   ```bash
   ./scripts/odoo.sh -u ecommerce_core --stop-after-init
   ```
4. See what Odoo stored:
   ```bash
   psql -h localhost -U odoo -d ecommerce_learning -c "select name, latest_version, state from ir_module_module where name = 'ecommerce_core'"
   ```
Question to answer: which value changed because of the upgrade, and where does Odoo keep the XML ids of this module?
