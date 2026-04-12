from math import log2
import os
import json
import secrets

# def sha512(message):
#     """
#     Реализация алгоритма хеширования SHA-512
#     """
    
#     # Инициализация констант
#     def right_rotate(x, n):
#         """Циклический сдвиг вправо"""
#         return (x >> n) | (x << (64 - n)) & 0xFFFFFFFFFFFFFFFF
    
#     # Начальные значения хеша (первые 64 бита дробных частей квадратных корней первых 8 простых чисел)
#     h0 = 0x6a09e667f3bcc908
#     h1 = 0xbb67ae8584caa73b
#     h2 = 0x3c6ef372fe94f82b
#     h3 = 0xa54ff53a5f1d36f1
#     h4 = 0x510e527fade682d1
#     h5 = 0x9b05688c2b3e6c1f
#     h6 = 0x1f83d9abfb41bd6b
#     h7 = 0x5be0cd19137e2179
    
#     # Константы (первые 64 бита дробных частей кубических корней первых 80 простых чисел)
#     k = [
#         0x428a2f98d728ae22, 0x7137449123ef65cd, 0xb5c0fbcfec4d3b2f, 0xe9b5dba58189dbbc,
#         0x3956c25bf348b538, 0x59f111f1b605d019, 0x923f82a4af194f9b, 0xab1c5ed5da6d8118,
#         0xd807aa98a3030242, 0x12835b0145706fbe, 0x243185be4ee4b28c, 0x550c7dc3d5ffb4e2,
#         0x72be5d74f27b896f, 0x80deb1fe3b1696b1, 0x9bdc06a725c71235, 0xc19bf174cf692694,
#         0xe49b69c19ef14ad2, 0xefbe4786384f25e3, 0x0fc19dc68b8cd5b5, 0x240ca1cc77ac9c65,
#         0x2de92c6f592b0275, 0x4a7484aa6ea6e483, 0x5cb0a9dcbd41fbd4, 0x76f988da831153b5,
#         0x983e5152ee66dfab, 0xa831c66d2db43210, 0xb00327c898fb213f, 0xbf597fc7beef0ee4,
#         0xc6e00bf33da88fc2, 0xd5a79147930aa725, 0x06ca6351e003826f, 0x142929670a0e6e70,
#         0x27b70a8546d22ffc, 0x2e1b21385c26c926, 0x4d2c6dfc5ac42aed, 0x53380d139d95b3df,
#         0x650a73548baf63de, 0x766a0abb3c77b2a8, 0x81c2c92e47edaee6, 0x92722c851482353b,
#         0xa2bfe8a14cf10364, 0xa81a664bbc423001, 0xc24b8b70d0f89791, 0xc76c51a30654be30,
#         0xd192e819d6ef5218, 0xd69906245565a910, 0xf40e35855771202a, 0x106aa07032bbd1b8,
#         0x19a4c116b8d2d0c8, 0x1e376c085141ab53, 0x2748774cdf8eeb99, 0x34b0bcb5e19b48a8,
#         0x391c0cb3c5c95a63, 0x4ed8aa4ae3418acb, 0x5b9cca4f7763e373, 0x682e6ff3d6b2b8a3,
#         0x748f82ee5defb2fc, 0x78a5636f43172f60, 0x84c87814a1f0ab72, 0x8cc702081a6439ec,
#         0x90befffa23631e28, 0xa4506cebde82bde9, 0xbef9a3f7b2c67915, 0xc67178f2e372532b,
#         0xca273eceea26619c, 0xd186b8c721c0c207, 0xeada7dd6cde0eb1e, 0xf57d4f7fee6ed178,
#         0x06f067aa72176fba, 0x0a637dc5a2c898a6, 0x113f9804bef90dae, 0x1b710b35131c471b,
#         0x28db77f523047d84, 0x32caab7b40c72493, 0x3c9ebe0a15c9bebc, 0x431d67c49c100d4c,
#         0x4cc5d4becb3e42b6, 0x597f299cfc657e2a, 0x5fcb6fab3ad6faec, 0x6c44198c4a475817
#     ]
    
#     # Преобразование сообщения в байты если это строка
#     if isinstance(message, str):
#         message = message.encode('utf-8')
    
#     # Подготовка сообщения
#     original_byte_len = len(message)
#     original_bit_len = original_byte_len * 8
    
#     # Добавление бита '1'
#     message += b'\x80'
    
#     # Добавление нулей пока длина не станет ≡ 896 mod 1024
#     while (len(message) * 8) % 1024 != 896:
#         message += b'\x00'
    
#     # Добавление длины исходного сообщения (128 бит)
#     message += original_bit_len.to_bytes(16, 'big')
    
#     # Разбиение сообщения на блоки по 1024 бита (128 байт)
#     for chunk_start in range(0, len(message), 128):
#         chunk = message[chunk_start:chunk_start + 128]
        
#         # Создание массива w[0..79] из 64-битных слов
#         w = [0] * 80
        
#         # Копирование первых 16 слов из chunk
#         for i in range(16):
#             w[i] = int.from_bytes(chunk[i*8:(i+1)*8], 'big')
        
#         # Расширение остальных слов
#         for i in range(16, 80):
#             s0 = right_rotate(w[i-15], 1) ^ right_rotate(w[i-15], 8) ^ (w[i-15] >> 7)
#             s1 = right_rotate(w[i-2], 19) ^ right_rotate(w[i-2], 61) ^ (w[i-2] >> 6)
#             w[i] = (w[i-16] + s0 + w[i-7] + s1) & 0xFFFFFFFFFFFFFFFF
        
#         # Инициализация рабочих переменных
#         a, b, c, d, e, f, g, h = h0, h1, h2, h3, h4, h5, h6, h7
        
#         # Основной цикл
#         for i in range(80):
#             S1 = right_rotate(e, 14) ^ right_rotate(e, 18) ^ right_rotate(e, 41)
#             ch = (e & f) ^ (~e & g)
#             temp1 = (h + S1 + ch + k[i] + w[i]) & 0xFFFFFFFFFFFFFFFF
            
#             S0 = right_rotate(a, 28) ^ right_rotate(a, 34) ^ right_rotate(a, 39)
#             maj = (a & b) ^ (a & c) ^ (b & c)
#             temp2 = (S0 + maj) & 0xFFFFFFFFFFFFFFFF
            
#             h = g
#             g = f
#             f = e
#             e = (d + temp1) & 0xFFFFFFFFFFFFFFFF
#             d = c
#             c = b
#             b = a
#             a = (temp1 + temp2) & 0xFFFFFFFFFFFFFFFF
        
#         # Добавление сжатого chunk к текущему хешу
#         h0 = (h0 + a) & 0xFFFFFFFFFFFFFFFF
#         h1 = (h1 + b) & 0xFFFFFFFFFFFFFFFF
#         h2 = (h2 + c) & 0xFFFFFFFFFFFFFFFF
#         h3 = (h3 + d) & 0xFFFFFFFFFFFFFFFF
#         h4 = (h4 + e) & 0xFFFFFFFFFFFFFFFF
#         h5 = (h5 + f) & 0xFFFFFFFFFFFFFFFF
#         h6 = (h6 + g) & 0xFFFFFFFFFFFFFFFF
#         h7 = (h7 + h) & 0xFFFFFFFFFFFFFFFF
    
#     # Формирование итогового хеша
#     digest = (h0.to_bytes(8, 'big') + h1.to_bytes(8, 'big') +
#               h2.to_bytes(8, 'big') + h3.to_bytes(8, 'big') +
#               h4.to_bytes(8, 'big') + h5.to_bytes(8, 'big') +
#               h6.to_bytes(8, 'big') + h7.to_bytes(8, 'big'))
    
#     return digest.hex()

# # Пример использования
# if __name__ == "__main__":
#     pub_key_path = input('Введите путь до публичного ключа: ')
#     if not os.path.exists(pub_key_path):
#         raise ValueError("Файл не существует")
    
#     private_key_path = input('Введите путь до приватного ключа: ')
#     if not os.path.exists(private_key_path):
#         raise ValueError("Файл не существует")
#     with open(pub_key_path, 'r') as pub_key_file:
#         pub_key = json.loads(pub_key_file.read())
        


# raw_file_input = input("Введите путь до файлы: ")
# if not os.path.exists(raw_file_input):
#     print("Файла не существует!")
#     import sys; sys.exit()

# pub_key_input = input("Введите путь до ключа: ")
# if not os.path.exists(pub_key_input):
#     print("Файла не существует!")
#     import sys; sys.exit()
with open(input("Введите путь до pub ключа: "), 'r') as pub_key:
    pub_key_dict = json.loads(pub_key.read())
    n = pub_key_dict["n"]
    e = pub_key_dict["e"]
    rsa_len = pub_key_dict["rsa_length"]
    


filename = input("Введите путь до входного файла: ")
def read_file_blocks(filename, block_size):
    """Генератор для чтения файла блоками фиксированного размера"""
    block_size = (n.bit_length() - 1) // 8 - 11
    with open(filename, 'rb') as f:
        while True:
            block = f.read(block_size)
            if not block:
                break
            yield block

def process_rsa_blocks(filename, n, e):
    """Обработка блоков файла с RSA"""
    block_size = (n.bit_length() - 1) // 8 - 11
    encrypted_blocks = []
    
    for i, block in enumerate(read_file_blocks(filename, block_size)):
        print(f"Обработка блока {i + 1}, размер: {len(block)} байт")
        
        # Здесь можно что-то сделать с блоком до RSA
        
        
        # RSA шифрование/дешифрование
        block = int.from_bytes(block, byteorder='big')
        encrypted_block = pow(block, e, n)
        encrypted_blocks.append(encrypted_block)
    
    return encrypted_blocks

        
output_path = input("Введите путь до выходного файла: ")
enc = process_rsa_blocks(filename, n, e)
with open('encrypted.bin', 'wb') as f:
    for block in enc:
        # Определяем размер блока (например, 256 байт для RSA 2048)
        block_bytes = block.to_bytes(rsa_len / 8, byteorder='big')
        f.write(block_bytes)
print("Файл зашифрован! ")

