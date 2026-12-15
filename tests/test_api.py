# Loyiha: DRF OpenAPI/Swagger Hujjatlashtirish va Pytest Testlar
# Muallif: Saparboyeva Dilnura Maqsud qizi (1004-guruh, 10-sinf)
import unittest

SAMPLE_DATA = [
    {
        "title": "Django REST Framework",
        "duration_weeks": 10
    },
    {
        "title": "FastAPI Microservices",
        "duration_weeks": 8
    },
    {
        "title": "Prompt Engineering",
        "duration_weeks": 6
    }
]

def filter_items(items, query=""):
    q = query.strip().lower()
    if not q:
        return items
    return [x for x in items if q in str(x.get("title", "")).lower()]

class TestCourseAPI(unittest.TestCase):
    def test_sample_dataset_not_empty(self):
        self.assertGreaterEqual(len(SAMPLE_DATA), 3)

    def test_search_filter(self):
        first_word = SAMPLE_DATA[0]["title"].split()[0]
        res = filter_items(SAMPLE_DATA, first_word)
        self.assertGreaterEqual(len(res), 1)

    def test_empty_query_returns_all(self):
        self.assertEqual(len(filter_items(SAMPLE_DATA, "")), len(SAMPLE_DATA))

if __name__ == "__main__":
    unittest.main()
