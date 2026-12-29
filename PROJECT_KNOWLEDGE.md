# Project Knowledge

## Architecture
```
Client (browser, Flutter, Postman, Python)
   -> Odoo HTTP server (routing, authentication)
      -> Controller or model method
         -> ORM (access rights, record rules)
            -> PostgreSQL
```
An **addon** (module) is a folder with `__manifest__.py`. Odoo finds addons through `addons_path`, and installs them per database. The **registry** is the set of models built in memory from all installed modules.

## Decisions
| Decision | Reason |
|---|---|
| Separate database `ecommerce_learning`, port 8070 | Experiments stay isolated from other databases |
| Project has its own `odoo.conf` | The existing Odoo installation is not modified |
| Extend built-in models instead of copying them | Keeps stock, accounting and payment integration |
| Create a module folder only when the module is built | A folder without a manifest is not a module |

## Module plan
| Module | Built on | Depends on |
|---|---|---|
| `ecommerce_core` (done) | `product` | `product` |
| `ecommerce_brand` | new model and `product.template` | core |
| `ecommerce_category` | `product.public.category` or `product.category` (decide in Phase 2) | core |
| `ecommerce_product` | `product.template` | brand, category |
| `ecommerce_inventory` | `stock` | product |
| `ecommerce_customer` | `res.partner` | core |
| `ecommerce_cart` | draft `sale.order` | product, customer |
| `ecommerce_order` | `sale.order` | cart |
| `ecommerce_payment` | `payment`, demo provider as mock gateway | order |
| `ecommerce_api` | custom controllers | business modules |

## Odoo 19 notes
- `/xmlrpc` and `/jsonrpc` are deprecated and scheduled for removal in Odoo 22. The replacement is `/json/2/<model>/<method>` with a bearer API key.
- SQL constraints are declared with `models.Constraint`. `_sql_constraints` is no longer supported.
- Security groups are grouped with `res.groups.privilege`.
- Custom routes can use `auth='bearer'`.
