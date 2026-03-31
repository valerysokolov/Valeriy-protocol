# encoder.py - Основной модуль протокола «Валерий»
# Версия 1.0.0

class ValeriyProtocol:
    def __init__(self):
        # Официальный маппинг протокола (Буква -> Уникальный ID)
        self.mapping = {
            'А': '5', 'Б': '24', 'В': '11', 'Г': '14', 'Д': '12', 
            'Е': '2', 'Ё': '2', 'Ж': '17', 'З': '28', 'И': '4', 'Й': '23',
            'К': '13', 'Л': '20', 'М': '7', 'Н': '6', 'О': '15', 
            'П': '22', 'Р': '10', 'С': '8', 'Т': '3', 'У': '9', 
            'Ф': '18', 'Х': '16', 'Ц': '26', 'Ч': '30', 'Ш': '31', 
            'Щ': '29', 'Ь': '25', 'Ъ': '25', 'Ы': '27', 'Э': '36', 
            'Ю': '19', 'Я': '21',
            # Цифры
            '1': '47', '2': '39', '3': '35', '4': '33', '5': '32',
            '6': '48', '7': '56', '8': '60', '9': '62', '0': '63',
            # Знаки препинания
            '.': '64', ',': '85', '?': '76', '!': '115', '-': '97', '/': '50', '=': '49'
        }
        # Автоматическое создание обратного словаря для декодирования
        self.reverse_mapping = {v: k for k, v in self.mapping.items()}

    def encode(self, text: str) -> str:
        """Преобразует текст в числовой код протокола."""
        text = text.upper()
        encoded_words = []
        for word in text.split():
            word_codes = [self.mapping[char] for char in word if char in self.mapping]
            if word_codes:
                encoded_words.append("-".join(word_codes))
        return "  ".join(encoded_words)

    def decode(self, code: str) -> str:
        """Преобразует числовой код обратно в текст."""
        words = code.split("  ")
        decoded_message = []
        for word in words:
            # Очистка от возможных пробелов вокруг тире
            tokens = word.replace(',', ' ').replace('-', ' ').split()
            decoded_word = "".join([self.reverse_mapping.get(t, "[?]") for t in tokens])
            decoded_message.append(decoded_word)
        return " ".join(decoded_message)

# Пример использования (если запускать файл напрямую)
if __name__ == "__main__":
    vp = ValeriyProtocol()
    test_text = "ПРИВЕТ МИР!"
    encoded = vp.encode(test_text)
    print(f"Текст: {test_text}")
    print(f"Закодировано: {encoded}")
    print(f"Расшифровано: {vp.decode(encoded)}")
