from validator import PostalValidator

def main():
    validator = PostalValidator()  # Создаем проверяльщик индексов
    
    while True:
        # Показываем меню пользователю
        print("\n1. Проверить индекс")
        print("2. Найти в файле") 
        print("3. Тесты")
        print("4. Выход")
        
        choice = input("Выберите: ")  # Ждем выбор пользователя
        
        if choice == "1":
            # Проверка одного индекса
            code = input("Введите индекс: ")
            if validator.check_code(code):
                print(" Корректный")
            else:
                print(" Некорректный")
        
        elif choice == "2":
            # Поиск индексов в файле
            file = input("Имя файла: ")
            codes = validator.find_in_file(file)
            if codes:
                print("Найдены:", codes)
            else:
                print("Не найдены")
        
        elif choice == "3":
            # Запуск автоматических тестов
            print("Запуск тестов...")
            import subprocess
            subprocess.run(["python", "-m", "unittest", "test_validator.py", "-v"])
            input("Нажмите Enter...")  # Ждем, чтобы пользователь увидел результаты
        
        elif choice == "4":
            break  # Выход из программы

if __name__ == "__main__":
    main()  # Запускаем программу