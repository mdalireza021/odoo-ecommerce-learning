# 1.1: Server, registry and module lifecycle

## Concepts
- **Server**: one Python process (`odoo-bin`). It serves HTTP and can serve several databases.
- **Addon (module)**: a folder in `addons_path` with `__manifest__.py`.
- **Registry**: the in-memory set of model classes for one database, built from its installed modules.
- **Environment** (`env`): your entry point to the registry, holding the database cursor, user and context. `env['product.template']` returns a model.

## Why it matters
Two databases on one server can have different modules, so each has its own registry. A field you add does not exist until the registry is rebuilt and the module is upgraded.

## Startup and install flow
1. Read the configuration and find addons through `addons_path`.
2. Read module states from the table `ir_module_module`.
3. Order installed modules by `depends`.
4. For each module (`odoo/modules/loading.py`, `load_module_graph`):
   1. upgrade only: run `pre` migration scripts
   2. import the Python package
   3. add its model classes to the registry
   4. install or upgrade only: create or alter tables, then load the `data` files
5. The server is ready.

## Three different "reloads"
| You changed | Needed |
|---|---|
| Python method logic | restart |
| Field, model, XML data, security, manifest `data` | `-u <module>`, then restart a server that was already running |
| View XML while developing | `--dev=xml` reads views from the files |

`--dev=reload` restarts automatically but needs the `watchdog` package, which is not installed in this virtualenv.

`-i` installs a module that is not installed. `-u` upgrades an installed one and the modules that depend on it.

## One model, many modules
`product.template` in this database is a single Python class combined from several modules: `product` defines it, and `mail`, `sms`, `web` and others add behaviour through inherited mixins and base models. Your later modules extend it the same way with `_inherit`, without editing Odoo's code.

## Hands-on
Open the Odoo shell. It rolls back when you exit unless you call `env.cr.commit()`.
```bash
./scripts/odoo.sh shell --no-http
```
Then type:
```python
len(env.registry.models)                      # 250 when this note was written
env['product.template']._table                # 'product_template'
env['product.template'].search_count([])      # 34 with demo data
[c.__module__ for c in type(env['product.template']).__mro__ if c.__module__.startswith('odoo.addons')]
env.ref('ecommerce_core.group_ecommerce_manager').all_implied_ids.mapped('full_name')
```

## Exercise
1. Predict: how many records does `env['ir.module.module'].search_count([('state', '=', 'installed')])` return: 1, 2 or about 30? Run it and explain the number.
2. In the shell, find the direct dependencies of your module:
   ```python
   env['ir.module.module'].search([('name', '=', 'ecommerce_core')]).dependencies_id.mapped('name')
   ```
3. Rename the menu "Products" to "All Products" in `views/ecommerce_menus.xml`. Restart the server without `-u` and check the menu. Then upgrade and check again. Explain the difference.
