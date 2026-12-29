# Troubleshooting

## `ERROR/3 Undefined substitution referenced: "---"` during install
Without a `description` in the manifest, Odoo renders the module `README.md` as reStructuredText, and Markdown tables break it. Add `description` to `__manifest__.py`.

## Address already in use
Another server holds port 8070. Find it with `lsof -nP -iTCP:8070 -sTCP:LISTEN` and stop it, or change `http_port`.

## A change does not appear
Restart the server for Python. Run `-u <module>` for XML, manifest or field changes.

## Module not listed
Check `addons_path`, the presence of `__manifest__.py`, and use Apps > Update Apps List in developer mode.

## `unrecognized parameters: shell`
An `odoo-bin` subcommand must come before `-c`. `scripts/odoo.sh` handles this.
