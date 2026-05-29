import struct
from constants import MAGIC, VERSION, INDEX_INTERVAL


class SSTableBuilder:
    def __init__(self, cache, file_path):
        self.cache = cache
        self.file_path = file_path

    def build(self):
        sorted_keys = sorted(self.cache.keys())

        # Строим данные
        data = b''
        index = []
        offset = 0

        for i, key in enumerate(sorted_keys):
            key_bytes = key.encode('utf-8')
            val_bytes = self.cache[key]
            entry = struct.pack('I', len(key_bytes)) + key_bytes + \
                    struct.pack('I', len(val_bytes)) + val_bytes
            data += entry

            if i % INDEX_INTERVAL == 0:
                index.append((key, offset))
            offset += len(entry)

        # Строим индекс
        index_data = b''
        for key, off in index:
            key_bytes = key.encode('utf-8')
            index_data += struct.pack('I', len(key_bytes)) + key_bytes + struct.pack('Q', off)

        # Заголовки
        header = struct.pack('IIQQ', MAGIC, VERSION, len(data), len(index_data))
        data_offset = len(header)
        index_offset = data_offset + len(data)
        footer = struct.pack('QQ', data_offset, index_offset)

        # Запись
        with open(self.file_path, 'wb') as f:
            f.write(header)
            f.write(data)
            f.write(index_data)
            f.write(footer)

        print(f"Сохранено: {len(self.cache)} записей, индекс: {len(index)} записей")