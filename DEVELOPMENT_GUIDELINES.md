# Development Guidelines

- Module names start with `ecommerce_`. Versions use `19.0.x.y.z`.
- Folders: `models/`, `views/`, `security/`, `data/`, `controllers/`, `tests/`.
- XML ids: `group_*`, `menu_*`, `<model>_view_<type>`, `<model>_action`.
- Prefer the ORM. Use SQL only for heavy reports or cases the ORM cannot express, always with parameters.
- Every model needs access rights. Use `sudo()` only with a written reason.
- No secrets in the repository.
- Each module has a `README.md` and a manifest `description`.
- Test business logic. Verify APIs against the Odoo 19 source.
- After a change: Python needs a server restart; XML, manifest or field changes also need `-u <module>`.
