from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestEcommerceSecurity(TransactionCase):

    def test_manager_implies_user(self):
        user_group = self.env.ref('ecommerce_core.group_ecommerce_user')
        manager_group = self.env.ref('ecommerce_core.group_ecommerce_manager')
        self.assertIn(user_group, manager_group.all_implied_ids)

    def test_admin_is_manager(self):
        admin = self.env.ref('base.user_admin')
        self.assertTrue(admin.has_group('ecommerce_core.group_ecommerce_manager'))

    def test_menu_opens_products(self):
        menu = self.env.ref('ecommerce_core.menu_ecommerce_products')
        self.assertEqual(menu.action.res_model, 'product.template')
