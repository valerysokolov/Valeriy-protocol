# main.py - Проверка работоспособности твоей библиотеки
try:
    # Импортируем класс из твоей собственной папки-пакета
    from valeriy_protocol.encoder import ValeriyProtocol
    
    # Создаем экземпляр шифратора
    vp = ValeriyProtocol()
    
    print("--- ТЕСТ БИБЛИОТЕКИ VALERIY-PROTOCOL ---")
    
    # 1. Тест кодирования
    my_phrase = "ИНВЕНТОР ВАЛЕРИЙ"
    secret_code = vp.encode(my_phrase)
    print(f"Фраза: {my_phrase}")
    print(f"В коде: {secret_code}")
    
    # 2. Тест декодирования
    decoded_phrase = vp.decode(secret_code)
    print(f"Расшифровка: {decoded_phrase}")
    
    if my_phrase == decoded_phrase:
        print("\n✅ УСПЕХ: Библиотека работает идеально!")
    else:
        print("\n❌ ОШИБКА: Расшифровка не совпала.")

except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("Проверь, есть ли файл __init__.py в папке valeriy_protocol")
except Exception as e:
    print(f"❌ Произошла ошибка: {e}")
