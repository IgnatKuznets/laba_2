import unittest
from validator import PostalValidator

class TestValidator(unittest.TestCase):
    def setUp(self):
        # Перед каждым тестом создаем новый объект проверяльщика
        self.v = PostalValidator()
    
    def test_good_codes(self):
        """Тест корректных почтовых индексов"""
        good = ["101000", "123456", "198765"]  # Правильные индексы
        for code in good:
            self.assertTrue(self.v.check_code(code))  # Должны вернуть True
    
    def test_bad_codes(self):
        """Тест некорректных почтовых индексов"""
        bad = ["000000", "712345", "12345", "1234567"]  # Неправильные индексы
        for code in bad:
            self.assertFalse(self.v.check_code(code))  # Должны вернуть False
    
    def test_find_codes(self):
        """Тест поиска индексов в тексте"""
        text = "Адреса: 101000 Москва, 123456 СПб"
        found = self.v.find_in_text(text)
        # Должны найти оба индекса
        self.assertEqual(found, ["101000", "123456"])

if __name__ == "__main__":
    unittest.main()  # Запускаем все тесты