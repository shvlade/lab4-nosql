import struct
import os
from constants import MAGIC, FOOTER_SIZE


class SSTableReader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.index = []
        self.data_offset = 0
        self._load_metadata()

    def _load_metadata(self):
        with open(self.file_path, 'rb') as f:
            # Проверяем магическое число
            f.seek(0)
            magic = struct.unpack('I', f.read(4))[0]
            if magic != MAGIC:
                raise ValueError(f"Неверный формат файла")

            # Читаем footer в конце файла
            f.seek(-FOOTER_SIZE, os.SEEK_END)
            data_offset, index_offset = struct.unpack('QQ', f.read(16))
            self.data_offset = data_offset

            # Читаем размер индекса из header
            f.seek(4 + 4 + 8)  # пропускаем magic, version, data_size
            index_size = struct.unpack('Q', f.read(8))[0]

            # Читаем индекс
            f.seek(index_offset)
            index_data = f.read(index_size)

            pos = 0
            while pos < len(index_data):
                key_len = struct.unpack('I', index_data[pos:pos + 4])[0]
                pos += 4
                key = index_data[pos:pos + key_len].decode('utf-8')
                pos += key_len
                offset = struct.unpack('Q', index_data[pos:pos + 8])[0]
                pos += 8
                self.index.append((key, offset))

    def get(self, key):
        # Бинарный поиск по индексу
        lo, hi = 0, len(self.index)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.index[mid][0] <= key:
                lo = mid + 1
            else:
                hi = mid

        start = self.index[lo - 1][1] if lo > 0 else 0

        # Поиск в блоке данных
        with open(self.file_path, 'rb') as f:
            f.seek(self.data_offset + start)

            while True:
                # Читаем ключ
                key_len_data = f.read(4)
                if len(key_len_data) < 4:
                    break

                key_len = struct.unpack('I', key_len_data)[0]
                stored_key = f.read(key_len).decode('utf-8')

                # Читаем значение
                val_len_data = f.read(4)
                if len(val_len_data) < 4:
                    break

                val_len = struct.unpack('I', val_len_data)[0]
                value = f.read(val_len)

                if stored_key == key:
                    return value

                if stored_key > key:
                    break
        return None