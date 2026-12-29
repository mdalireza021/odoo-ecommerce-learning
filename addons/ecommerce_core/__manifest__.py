{
    'name': 'E-commerce Core',
    'version': '19.0.1.0.0',
    'summary': 'Base groups and menu for the e-commerce learning project',
    # Set here so Odoo does not render README.md as reStructuredText.
    'description': 'Security groups and root menu for the e-commerce modules.',
    'category': 'Sales',
    'author': 'E-commerce Learning Project',
    'license': 'LGPL-3',
    'depends': ['product'],
    # Loaded top to bottom: groups must exist before the menu refers to them.
    'data': [
        'security/ecommerce_security.xml',
        'views/ecommerce_menus.xml',
    ],
    'application': True,
    'installable': True,
}
