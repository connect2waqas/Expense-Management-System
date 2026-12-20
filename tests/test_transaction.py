import unittest
from decimal import Decimal

from expense_tracker.models.transaction import Transaction

class TestTransaction(unittest.TestCase):
       
     def test_transaction_accepts_valid_id(self):
        transaction = Transaction(1,"expense",Decimal("1500.50"),"Food","2026-12-20","Dinner")
        self.assertEqual(1,transaction.transaction_id)

     def test_transaction_rejects_zero_id(self):
        with self.assertRaises(ValueError):
            Transaction(0,"expense",Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_rejects_negative_id(self):
        with self.assertRaises(ValueError):
            Transaction(-1,"expense",Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_rejects_float_id(self):
        with self.assertRaises(TypeError):
            Transaction(5.5,"expense",Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_rejects_string_id(self):
        with self.assertRaises(TypeError):
            Transaction("1456","income",Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_rejects_boolean_id(self):
            with self.assertRaises(TypeError):
                Transaction(False,"expense",Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_accepts_expense_type(self):
        transaction = Transaction(1,"expense",Decimal("1500.50"),"Food","2026-12-20","Dinner")
        self.assertEqual("expense",transaction.transaction_type)

     def test_transaction_accepts_income_type(self):
            transaction = Transaction(1,"income",Decimal("1500.50"),"Salary","2026-12-20","Dinner")
            self.assertEqual("income",transaction.transaction_type)

     def test_transaction_rejects_unsupported_type(self):
         with self.assertRaises(ValueError):
              Transaction(1,"transfer",Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_rejects_non_string_type(self):
         with self.assertRaises(TypeError):
              Transaction(1,123,Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_accepts_valid_decimal_amount(self):
         transaction = Transaction(1,"expense",Decimal("1500.50"),"Food","2026-12-20","Dinner")
         self.assertEqual(Decimal("1500.50"),transaction.amount)
         self.assertIsInstance(transaction.amount,Decimal)

     def test_transaction_rejects_non_decimal_amount(self):
         with self.assertRaises(TypeError):
              Transaction(1,"expense","1500.50","Food","2026-12-20","Dinner")

     def test_transaction_rejects_zero_amount(self):
         with self.assertRaises(ValueError):
              Transaction(1,"expense",Decimal("0"),"Food","2026-12-20","Dinner")

     def test_transaction_rejects_negative_amount(self):
         with self.assertRaises(ValueError):
              Transaction(1,"expense",Decimal("-1"),"Food","2026-12-20","Dinner")

     def test_transaction_rejects_non_finite_amount(self):
         with self.assertRaises(ValueError):
              Transaction(1,"expense",Decimal("Infinity"),"Food","2026-12-20","Dinner")

     def test_transaction_rejects_amount_with_more_than_two_decimal_places(self):
         with self.assertRaises(ValueError):
              Transaction(1,"expense",Decimal("1500.5000"),"Food","2026-12-20","Dinner")

     def test_transaction_accepts_income_category(self):
         transaction = Transaction(1,"income",Decimal("1500.50"),"Salary","2026-12-20","Dinner")
         self.assertEqual("Salary",transaction.category)

     def test_transaction_accepts_expense_category(self):
         transaction = Transaction(1,"expense",Decimal("1500.50"),"Food","2026-12-20","Dinner")
         self.assertEqual("Food",transaction.category)

     def test_transaction_rejects_unknown_category(self):
         with self.assertRaises(ValueError):
              Transaction(1,"expense",Decimal("1500.50"),"Gaming","2026-12-20","Dinner")

     def test_transaction_rejects_category_not_allowed_for_type(self):
         with self.assertRaises(ValueError):
              Transaction(1,"expense",Decimal("1500.50"),"Salary","2026-12-20","Dinner")

     def test_transaction_rejects_non_string_category(self):
         with self.assertRaises(TypeError):
              Transaction(1,"expense",Decimal("1500.50"),23,"2026-12-20","Dinner")

     def test_transaction_accepts_valid_date(self):
         transaction = Transaction(1,"expense",Decimal("1500.50"),"Food","2026-12-20","Dinner")
         self.assertEqual("2026-12-20",transaction.date)
     def test_transaction_rejects_invalid_date_format(self):
         with self.assertRaises(ValueError):
             Transaction(1,"expense",Decimal("1500.50"),"Food","20261220","Dinner")

     def test_transaction_rejects_invalid_calendar_date(self):
         with self.assertRaises(ValueError):
             Transaction(1,"expense",Decimal("1500.50"),"Food","2026-02-30","Dinner")

     def test_transaction_rejects_non_string_date(self):
         with self.assertRaises(TypeError):
             Transaction(1,"expense",Decimal("1500.50"),"Food",20260530,"Dinner")

     def test_transaction_defaults_description_to_empty_string(self):
         transaction = Transaction(1,"expense",Decimal("1500.50"),"Food","2026-05-30",)
         self.assertEqual("",transaction.description)

     def test_transaction_accepts_description(self):
          transaction = Transaction(1,"expense",Decimal("1500.50"),"Food","2026-05-30","Dinner")
          self.assertEqual("Dinner",transaction.description)

     def test_transaction_rejects_non_string_description(self):
         with self.assertRaises(TypeError):
          Transaction(1,"expense",Decimal("1500.50"),"Food","2026-05-30",23)
