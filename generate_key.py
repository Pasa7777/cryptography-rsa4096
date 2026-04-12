import secrets
import math
import json
bits_count = 4096
print("Идет генерация ключей может занять значительное время...")
#=======================================================================================
# Числа для генерации ключей
def is_prime(n, k=128):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    
    prime = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 
                    101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 
                    197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 
                    311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 
                    431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547, 
                    557, 563, 569]
    for i in prime:
        if n % i == 0:
            return False
    
    """Проверяет, является ли число n вероятно простым, используя тест Миллера-Рабина."""
    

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




def generate_p_and_q():
    print("Генерация p")
    p = generate_large_prime(bits_count)
    q = 0
    while True:
        print("Генерация q")
        q = generate_large_prime(bits_count)
        if p == q:
            continue
        n = p * q
        min_diff = 1 << (bits_count // 2 - 100)
        if abs(p - q) > min_diff:
            break
    return [p, q, n]

pqn = generate_p_and_q()
eiler_n = (pqn[0]-1) * (pqn[1]-1)

print("Генерация e")
if math.gcd(65537, eiler_n) == 1:
    e = 65537
else:
    e = 65539
    while not (math.gcd(e, eiler_n) == 1):
        e += 2
        if e > 1000000:
            raise ValueError("Не удалось найти подходящее e")

print("Генерация d")
d = pow(e, -1, eiler_n)


#Запись ключей в файл
pub_key = {
    "rsa_length" : bits_count,
    "e" : e,
    "n" : pqn[2]
}
with open("public_key.txt", 'w') as public_key_txt:
    public_key_txt.write(json.dumps(pub_key, indent=4))
    print("Публичный ключ записан в файл public-key.txt")

private_key = {
    "rsa_length" : bits_count,
    "d" : d,
    "n" : pqn[2]
}
with open("private_key.txt", 'w') as private_key_txt:
    private_key_txt.write("# WARNING! SECRET KEY! DO NOT SHARE!\n")
    private_key_txt.write(json.dumps(private_key, indent=4))

print("Приватный ключ записан в файл private-key.txt")