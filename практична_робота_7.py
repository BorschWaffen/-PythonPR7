import string

def simple_version():
    """Спрощена версія програми з обробкою помилок"""
    
    # а) Створення файлу TF20_1
    try:
        with open('TF20_1.txt', 'w', encoding='utf-8') as f:
            f.write("Привіт, світе! Це тест.\n")
            f.write("Python - мова програмування.\n")
            f.write("Шукаємо найдовші слова у тексті.\n")
        print("Файл TF20_1.txt створено успішно!")
    except Exception as e:
        print(f"Помилка при створенні TF20_1: {e}")
        return

    # б) Читання TF20_1 та створення TF20_2
    try:
        with open('TF20_1.txt', 'r', encoding='utf-8') as f:
            text = f.read()
        
        # Видаляємо розділові знаки
        for punct in string.punctuation:
            text = text.replace(punct, ' ')
        
        words = text.split()
        
        if not words:
            print("Файл порожній!")
            return
        
        # Знаходимо найдовші слова
        max_len = len(max(words, key=len))
        longest_words = [word for word in words if len(word) == max_len]
        
        with open('TF20_2.txt', 'w', encoding='utf-8') as f:
            f.write(' '.join(longest_words))
        
        print(f"Найдовші слова ({max_len} букв) записано у TF20_2.txt")
        
    except FileNotFoundError:
        print("Файл TF20_1.txt не знайдено!")
        return
    except Exception as e:
        print(f"Помилка обробки: {e}")
        return

    # в) Читання та форматування TF20_2
    try:
        with open('TF20_2.txt', 'r', encoding='utf-8') as f:
            words = f.read().split()
        
        print("\nРезультат (по 5 слів у рядок):")
        print("-" * 40)
        
        for i in range(0, len(words), 5):
            print(' '.join(words[i:i+5]))
            
    except FileNotFoundError:
        print("Файл TF20_2.txt не знайдено!")
    except Exception as e:
        print(f"Помилка виводу: {e}")

# Запуск програми
if __name__ == "__main__":
    simple_version()