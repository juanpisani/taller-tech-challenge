import unittest

from mini_venmo import MiniVenmo


class TestMiniVenmo(unittest.TestCase):
    def setUp(self):
        self.app = MiniVenmo()
        self.bobby = self.app.create_user("Bobby", 10.0)
        self.carol = self.app.create_user("Carol")

    def test_create_user(self):
        self.assertEqual(self.bobby.username, 'Bobby')
        self.assertEqual(self.bobby.balance, 10.0)

    def test_payment_with_balance(self):
        # bobby has 10 and pays 5, balance should be used, so change in the balance should be reflected
        self.bobby.pay(self.carol, 5, "Coffee")
        self.assertEqual(self.bobby.balance, 5.0)
        self.assertEqual(self.carol.balance, 5.0)

    def test_payment_without_balance(self):
        # bobby pays 15 so credit card should be used and balance should not change, carol balance should change
        self.bobby.pay(self.carol, 15, "Coffee")
        self.assertEqual(self.bobby.balance, 10.0)
        self.assertEqual(self.carol.balance, 15.0)

    def test_friendship_and_feed(self):
        self.bobby.add_friend(self.carol)
        self.bobby.pay(self.carol, 1.0, "Coffee")

        feed = self.app.render_feed()
        self.assertIn("Bobby and Carol are now friends", feed)
        self.assertIn("Bobby paid Carol 1.0 for Coffee with USER_BALANCE", feed)



if __name__ == '__main__':
    unittest.main()
