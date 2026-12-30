import unittest
from unittest.mock import patch
from campus import page
from engine import ask, URL, CARDS


class TestCampus(unittest.TestCase):
    def test_private(self):
        self.assertEqual(ask("mi ventana de inscripción")[3], ["https://portal.udp.cl/"])

    def test_conflict(self):
        self.assertEqual(ask("matrícula renovantes con gratuidad")[3], [URL["M"], URL["R"]])

    def test_missing_source(self):
        with patch.dict(URL, R=""):
            self.assertEqual(ask("mensaje de ventana")[1], "fuera")

    def test_wrong_year(self):
        with patch.dict(CARDS, inicio=["publica","R",2026,"inscripción"]):
            self.assertEqual(ask("inscripción")[1], "fuera")
        self.assertEqual(ask("inscripción 2028")[1], "fuera")

    def test_escape(self):
        self.assertNotIn(b"<script>", page("<script>"))

    def test_no_match(self):
        self.assertEqual(ask("biblioteca")[1], "fuera")
