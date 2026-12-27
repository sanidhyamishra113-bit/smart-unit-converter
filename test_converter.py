import unittest
from unit_converter import convert_length, convert_weight, convert_temperature


class TestLength(unittest.TestCase):


    def test_m_to_m(self):
        self.assertEqual(convert_length(1, "km", "m"), 1000)

    def test_m_to_cm(self):
        self.assertEqual(convert_length(2.5, "m", "cm"), 250)

    def test_cm_to_inch(self):
        self.assertAlmostEqual(convert_length(100,"cm", "inch"), 39.3701, places=4)

    def test_inch_to_cm(self):
        self.assertEqual(convert_length(12,"inch", "cm"), 30.48)

    def test_unknown_unit(self):
        with self.assertRaises(ValueError):
            convert_length(5, "mile", "km")

class TestWeight(unittest.TestCase):

    def test_kg_to_g(self):
        self.assertEqual(convert_weight(1, "kg", "g"), 1000)

    def test_lb_to_kg(self):
        self.assertAlmostEqual(convert_weight(1,"lb", "kg"), 0.4536, places = 4)

    def test_kg_to_lb(self):
        self.assertAlmostEqual(convert_weight(70,"kg", "lb"), 154.3236, places =4)

    def test_g_to_lb(self):
        self.assertAlmostEqual(convert_weight(250, "g", "lb"), 0.5512, places=4)

    def test_lb_to_g(self):
        self.assertAlmostEqual(convert_weight(2.2, "lb", "g"), 997.9032, places= 4)

    def test_unknown_weight_unit(self):
        with self.assertRaises(ValueError):
            convert_weight(5, "stone", "kg")

class TestTemperature(unittest.TestCase):

    def test_c_to_f(self):
        self.assertAlmostEqual(
            convert_temperature(0, "C", "F"), 32, places=4
        )

    def test_f_to_c(self):
        self.assertAlmostEqual(
            convert_temperature(98.6, "F", "C"), 37, places=4
        )

    def test_c_to_k(self):
        self.assertAlmostEqual(
            convert_temperature(25, "C", "K"), 298.15, places=4
        )

    def test_k_to_c(self):
        self.assertAlmostEqual(
            convert_temperature(0, "K", "C"), -273.15, places=4
        )

    def test_below_absolute_zero(self):
        with self.assertRaises(ValueError):
            convert_temperature(-300, "C", "F")
if __name__ == "__main__":
    unittest.main()