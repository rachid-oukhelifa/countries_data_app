from django.test import TestCase
from django.urls import reverse
from countries.models import Country


class CountryTests(TestCase):

    def setUp(self):
        Country.objects.create(
            cca3="TST",
            cca2="TS",
            name="Testland",
            capital="Test City",
            region="Test Region",
            population=1000,
        )

    def test_country_created(self):
        """verifie que le pays est bien créé"""
        self.assertEqual(Country.objects.count(), 1)

    def test_country_list_page(self):
        """la page liste fonctionne"""
        response = self.client.get("/countries/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Testland")

    def test_country_detail_page(self):
        """la page détail fonctionne"""
        response = self.client.get("/countries/TST/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Testland")

    def test_stats_page(self):
        """la page stats fonctionne"""
        response = self.client.get("/stats/")
        self.assertEqual(response.status_code, 200)