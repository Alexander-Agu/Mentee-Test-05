import unittest
from chai import *

class TestLogic(unittest.TestCase):

    def test_gatekeeper(self):
        # Stops at 99, ignores 10 and 12
        self.assertEqual(gatekeeper([2, 4, 6, 99, 10, 12]), [2, 4, 6])
        # Empty list handling
        self.assertEqual(gatekeeper([]), [])

    def test_string_cleaner(self):
        # 'y' at end stays
        self.assertEqual(string_cleaner("flyby"), "flyby")
        # 'y' in middle is removed if you treat it as a vowel (usually a,e,i,o,u)
        # Note: Standard logic treats a,e,i,o,u as vowels.
        self.assertEqual(string_cleaner("syzygy"), "syzyg")

    def test_find_peak(self):
        # 5 is greater than 1 and 2
        self.assertEqual(find_peak([1, 5, 2, 6, 3]), 1)
        # No peaks in a flat or rising list
        self.assertEqual(find_peak([1, 2, 3, 4]), -1)

    def test_check_stock(self):
        inv = [
            {"name": "Apples", "stock": 2, "status": "active"},
            {"name": "Pears", "stock": 10, "status": "active"},
            {"name": "Bananas", "stock": 1, "status": "discontinued"}
        ]
        self.assertEqual(check_stock(inv), ["Apples"])

    def test_alt_sum(self):
        # Index 0 (10) + Index 2 (-(-5)) = 15
        self.assertEqual(alt_sum([10, 5, -5, 2]), 15)
        # Single element
        self.assertEqual(alt_sum([7]), 7)

    def test_validate_user(self):
        self.assertTrue(validate_user("Alpha123"))
        self.assertFalse(validate_user("A 123")) # Space
        self.assertFalse(validate_user("1Alpha")) # Starts with digit
        self.assertFalse(validate_user("Abc"))    # Too short

    def test_compact(self):
        self.assertEqual(compact([1, 1, 2, 2, 2, 3, 1]), [1, 2, 3, 1])
        self.assertEqual(compact([]), [])

    def test_mask_pass(self):
        self.assertEqual(mask_pass("secret123"), "#####1123")
        self.assertEqual(mask_pass("12345"), "12345")

    def test_heat_wave(self):
        self.assertTrue(heat_wave([31, 32, 33]))
        self.assertFalse(heat_wave([31, 32, 29, 35, 35]))

    def test_budgeter(self):
        # Can pay 60 (remains 40), cannot pay 50. Total paid: 1.
        self.assertEqual(calculate_remaining(100, [60, 50, 10]), (40, 1))
        # Can pay nothing
        self.assertEqual(calculate_remaining(10, [50, 60]), (10, 0))
    
    def test_reconciler(self):
        self.assertEqual(reconcile_transactions([1], [{"id": 1}, {"id": 2}]), [2])

    def test_deep_get(self):
        data = {"a": {"b": 1}}
        self.assertEqual(deep_get(data, ["a", "b"]), 1)
        self.assertEqual(deep_get(data, ["a", "c"]), "Not Found")

    def test_conflicts(self):
        self.assertTrue(has_scheduling_conflict([(9, 12), (11, 14)]))
        self.assertFalse(has_scheduling_conflict([(9, 10), (11, 12)]))

    def test_smart_log(self):
        data = [{"id": 1, "status": 200}, {"id": 1, "status": 200}, {"id": 2, "status": 500}, {"id": 2, "status": 500}]
        result = smart_log(data)
        self.assertEqual(len(result), 3)

    def test_gaps(self):
        self.assertEqual(find_gaps([0, 10, 30], 10), [20])

    def test_weight(self):
        data = {"weight": 10, "sub_pkgs": [{"weight": 5}]}
        self.assertEqual(total_shipment_weight(data), 15)

if __name__ == "__main__":
    unittest.main()