import secrets
import math
bits_count = 4096
print("Идет генерация ключей может занять значительное время...")
#=======================================================================================
# Числа для генерации ключей
def is_prime(n, k=128):
    """Проверяет, является ли число n вероятно простым, используя тест Миллера-Рабина."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    # Представляем n-1 как (2^r * d)
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    # Проводим k тестов
    for _ in range(k):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_large_prime(bits=4096):
    """Генерирует простое число заданной битовой длины."""
    while True:
        num = secrets.randbits(bits)
        # Устанавливаем старший и младший биты в 1 для обеспечения нужной длины и нечётности
        num |= (1 << (bits - 1)) | 1
        if is_prime(num) and num.bit_length() == bits:   
            return num

#==================================================================================================




print("Генерация p")
p = generate_large_prime(bits_count)
q = 0
while True:
    print("Генерация q")
    q = generate_large_prime(bits_count)
    if p == q:
        continue
    n = p * q
    if abs(p - q)* 10 >= math.isqrt(n):          
        break

eiler_n = (p-1) * (q-1)

print("Генерация e")
if math.gcd(65537, eiler_n) == 1:
    e = 65537
else:
    e = 65537
    while not (math.gcd(e, eiler_n) == 1):
        e += 2
        if e > 1000000:
            raise ValueError("Не удалось найти подходящее e")

print("Генерация d")
d = pow(e, -1, eiler_n)
if d.bit_length() < (n.bit_length() // 2):
    print("Генерация p")
    p = generate_large_prime(bits_count)
    q = 0
    while True:
        print("Генерация q")
        q = generate_large_prime(bits_count)
        if p == q:
            continue
        n = p * q
        if abs(p - q) >= math.isqrt(n) / 10:          
            break

    eiler_n = (p-1) * (q-1)

    print("Генерация e")
    if math.gcd(65537, eiler_n) == 1:
        e = 65537
    else:
        e = 65537
        while not (math.gcd(e, eiler_n) == 1):
            e += 2
            if e > 1000000:
                raise ValueError("Не удалось найти подходящее e")
    d = pow(e, -1, eiler_n)    



#Запись ключей в файл
with open("public-key.txt", 'w') as public_key_txt:
    public_key_txt.write(
        f"e = {e}\n" +
        f"n = {n}")
print("Публичный ключ записан в файл public-key.txt")

with open("private-key.txt", 'w') as private_key_txt:
    private_key_txt.write("# WARNING! SECRET KEY! DO NOT SHARE!\n")
    private_key_txt.write(
        f"d = {d}\n" +
        f"n = {n}")

print("Приватный ключ записан в файл private-key.txt")