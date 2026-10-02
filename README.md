# SSTable на Python

> Учебное key-value хранилище в формате SSTable: бинарная запись, разреженный индекс и поиск по ключу.

**Стек:** Python · struct · стандартная библиотека

## Идея

Минимальный учебный пример **SSTable** (Sorted String Table): пары ключ–значение сортируются и записываются в бинарный файл, после чего значения можно читать по ключу.

| Файл | Назначение |
| --- | --- |
| `builder.py` | Сортировка ключей, запись данных и разреженного индекса |
| `reader.py` | Чтение метаданных, бинарный поиск по индексу и поиск внутри блока |
| `constants.py` | Константы формата |
| `main.py` | Демонстрация записи и чтения |

## Запуск

```bash
git clone https://github.com/shvlade/lab4-nosql.git
cd lab4-nosql
python main.py
```

Внешние Python-пакеты не нужны. Демонстрация создаёт 10 000 обычных и два граничных ключа, перезаписывает `test.sst` и печатает результаты `GET`, включая отсутствующий ключ.

## Пример API

```python
from builder import SSTableBuilder
from reader import SSTableReader

SSTableBuilder({"hello": b"world"}, "example.sst").build()
reader = SSTableReader("example.sst")
print(reader.get("hello"))  # b'world'
print(reader.get("missing"))  # None
```

Формат: заголовок → отсортированные записи → разреженный индекс → footer со смещениями. В реализации `struct` использует нативный порядок байт: переносимость между архитектурами и промышленное хранение данных не заявляются.

---

[← Профиль и другие проекты](https://github.com/shvlade) · [Каталог проектов](https://github.com/shvlade/shvlade/blob/main/PROJECTS.md)
