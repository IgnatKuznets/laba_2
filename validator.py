import re  # Библиотека для работы с регулярными выражениями

class PostalValidator:
    def __init__(self):
        # Регулярное выражение для почтовых индексов России:
        # \b - граница слова, [1-6] - первая цифра от 1 до 6, \d{5} - еще 5 цифр
        self.pattern = r'\b[1-6]\d{5}\b'
    
    def check_code(self, code):
        """Проверяет один индекс на корректность"""
        # fullmatch проверяет, что вся строка подходит под шаблон
        return bool(re.fullmatch(self.pattern, code.strip()))
    
    def find_in_text(self, text):
        """Ищет все почтовые индексы в тексте"""
        # findall находит все совпадения с шаблоном в тексте
        return re.findall(self.pattern, text)
    
    def find_in_file(self, filename):
        """Ищет почтовые индексы в файле"""
        try:
            # Открываем файл, читаем содержимое и ищем индексы
            with open(filename, 'r', encoding='utf-8') as f:
                return self.find_in_text(f.read())
        except:
            # Если файл не найден или ошибка чтения - возвращаем пустой список
            return []