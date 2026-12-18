import unittest
from app import reponse

class TestApp(unittest.TestCase):
    def test_accueil(self):
        self.assertEqual(reponse("/")[0], 200)

    def test_health(self):
        self.assertEqual(reponse("/health"), (200, "OK"))

    def test_404(self):
        self.assertEqual(reponse("/x")[0], 404)

if __name__ == "__main__":
    unittest.main()
