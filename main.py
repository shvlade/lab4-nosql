from builder import SSTableBuilder
from reader import SSTableReader

# 1. Заполняем кэш 10000 значений
print("Заполняем кэш...")
cache = {}
for i in range(10000):
    cache[f"key_{i:04d}"] = f"value_{i}".encode('utf-8')

# Добавляем тестовые ключи
cache["aaa_first"] = b"first_value"
cache["zzz_last"] = b"last_value"

# 2. Сохраняем на диск
print("Сохраняем SSTable...")
builder = SSTableBuilder(cache, "test.sst")
builder.build()

# 3. Создаём новый кэш и читаем
print("Читаем SSTable...")
reader = SSTableReader("test.sst")

# 4. Проверяем GET
print("\nПроверка GET:")
test_keys = ["aaa_first", "key_0000", "key_4999", "key_9999", "zzz_last", "not_exist"]

for key in test_keys:
    val = reader.get(key)
    if val:
        print(f"   GET('{key}') -> {val.decode('utf-8')}")
    else:
        print(f"   GET('{key}') -> None")
