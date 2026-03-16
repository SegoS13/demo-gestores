from django.test import TestCase
from django.urls import reverse


class DashboardTests(TestCase):
    def test_dashboard_renders(self):
        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Seguimiento profesional de gestores de campo")

    def test_geomarks_view_renders(self):
        response = self.client.get(reverse("geomarks"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Creacion de geomarcas")

    def test_gestores_info_renders(self):
        response = self.client.get(reverse("gestores-info"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Informacion del equipo de gestores")

    def test_clients_view_renders(self):
        response = self.client.get(reverse("clients"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Clientes programados para visita")

    def test_recorrido_view_renders(self):
        response = self.client.get(reverse("recorrido"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Recorrido diario por gestor")

    def test_metrics_dashboard_renders(self):
        response = self.client.get(reverse("metrics-dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Resumen ejecutivo del equipo de campo")

    def test_simulation_feed_returns_agents(self):
        response = self.client.get(reverse("simulation-feed"))

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertIn("summary", payload)
        self.assertIn("agents", payload)
        self.assertEqual(len(payload["agents"]), 10)
