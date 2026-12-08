import unittest
from controller import step

class ControllerTests(unittest.TestCase):
    def test_low_level(self):
        self.assertEqual(step(20, False, True, False, 2), (23, True))
    def test_high_level(self):
        self.assertEqual(step(80, True, True, False, 2), (78, False))
    def test_manual_override(self):
        self.assertEqual(step(95, True, False, True, 2), (93, False))
    def test_empty_tank(self):
        self.assertEqual(step(0, False, False, False, 2), (0, False))

if __name__ == "__main__":
    unittest.main()
