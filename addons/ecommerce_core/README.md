# E-commerce Core (`ecommerce_core`)

## Purpose
Base module of the project. Other `ecommerce_*` modules will depend on it.

## Business requirements
- One place for e-commerce access groups.
- One "E-commerce" menu that later modules add entries to.

## Dependencies
`product` (built into Odoo).

## Folder structure
```
ecommerce_core/
├── __init__.py
├── __manifest__.py
├── security/ecommerce_security.xml
├── views/ecommerce_menus.xml
└── tests/test_security.py
```

## Models and fields
None yet. No relationships.

## Views and menus
- `menu_ecommerce_root`: "E-commerce", visible to group User.
- `menu_ecommerce_products`: opens `product.product_template_action`.

## Security
| Group | Implies | Assigned by default |
|---|---|---|
| User | `base.group_user` | nobody |
| Manager | User | root, admin |

There is no `ir.model.access.csv` because the module defines no model.

## Install, upgrade, test
From the project root, with the server stopped:
```bash
./scripts/odoo.sh -i ecommerce_core --stop-after-init
```
```bash
./scripts/odoo.sh -u ecommerce_core --stop-after-init
```
```bash
./scripts/odoo.sh -u ecommerce_core --test-enable --test-tags /ecommerce_core --stop-after-init
```

## API integration
None yet.
