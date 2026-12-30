import unittest
from engine import ask


class Revision(unittest.TestCase):
    def test_exploratory(self):
        self.assertEqual(sum(line.startswith(("|¿", "|Renuevo", "|Soy")) for line in open_readme().splitlines()), 6)
        for line in open_readme().splitlines():
            if line.startswith(('|¿', '|Renuevo', '|Soy')):
                _, q, lexical, original, expected, _ = line.split('|')
                with self.subTest(q=q):
                    self.assertEqual(ask(q, False)[1], lexical)
                    self.assertEqual(ask(q)[1], expected)


def open_readme():
    from engine import ROOT
    return (ROOT / 'README.md').read_text(encoding='utf8')
