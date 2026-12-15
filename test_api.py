# Loyiha: DRF Swagger (OpenAPI) Hujjatlashtirish va API Testlar
# Muallif: Saparboyeva Dilnura Maqsud qizi (1004-guruh, 10-sinf)

import unittest

def calculate_discount(price: float, percent: float) -> float:
    if price < 0 or not (0 <= percent <= 100):
        raise ValueError("Noto'g'ri qiymat")
    return round(price * (1 - percent / 100), 2)

class TestApiBusinessLogic(unittest.TestCase):
    def test_discount_10_percent(self):
        self.assertEqual(calculate_discount(100000, 10), 90000.0)

    def test_zero_discount(self):
        self.assertEqual(calculate_discount(50000, 0), 50000.0)

    def test_invalid_percent_raises(self):
        with self.assertRaises(ValueError):
            calculate_discount(50000, 150)

if __name__ == "__main__":
    unittest.main()
