import unittest

from queries import Document, DocumentSection, Section, g1, g2, g3


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.docs = [Document(1, "Акт"), Document(2, "План"),
                     Document(3, "архив")]
        self.sections = [Section(10, "Итоги", 9, 1),
                         Section(20, "Введение", 3, 1),
                         Section(30, "Сроки", 5, 2)]

    def test_g1(self):
        # Регистр первой буквы не важен. Пустой документ остаётся в ответе.
        self.assertEqual(g1(self.docs, self.sections), [
            ("Акт", ["Итоги", "Введение"]), ("архив", [])
        ])

    def test_g2(self):
        # Для акта берётся максимум из 9 и 3. У архива разделов нет.
        self.assertEqual(g2(self.docs, self.sections), [
            ("План", 5), ("Акт", 9)
        ])

    def test_g3(self):
        # Раздел 10 связан с двумя документами. Порядок связей перемешан.
        links = [DocumentSection(2, 10), DocumentSection(1, 10),
                 DocumentSection(1, 20)]
        self.assertEqual(g3(self.docs, self.sections, links), [
            ("Акт", "Введение"), ("Акт", "Итоги"), ("План", "Итоги")
        ])


if __name__ == "__main__":
    unittest.main()
