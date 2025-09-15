from sympy import symbols, Eq, solve

# Данные из задачи (перевод из hex в int)
n = int("45f9a1a7b27926c4310c4aec745f069487cb4ae65c717d43014012ba3520008a5fae47d12490c9349b49a50737ae8225271ed1f64d2c8bffe7f4c5022e188316ab96eada430e47af5a4ab879a211d3077f7f1dc230e15f7a6f531eb8a2c97a5ec0f070ea1e2425e27db89eb70e7c03387ecf51736aef8ef0b0c389781728bd3", 16)
e = 5
c1 = int("525a04be10f92bc34e0f3fb9990a324a4519b946182e1530b827160b379d073f8556df0b7c778ebde881eb6b55e33ef8e5ec9d9e8fed7661f224090dfbf81838729ceb7bc9fc9109528551ecc28abcb0228e3a40d47f48f15b", 16)
c2 = int("525a04be10f92bc34e0f3fb9990a324a451fd7512f0acce5fda8514c0fd461676b0d6b946a3ed1375a7b5981d64ecbda4699a7133886af3163570d9ddf8580986048393f13b274c2967ae1d4386d8ce41731e343964ce00c00", 16)

# Разница шифротекстов
delta_c = (c2 - c1) % n

# Перебор m1 с учетом разности
m1 = symbols('m1', integer=True)
eq = Eq((m1 + 1)**e - m1**e, delta_c)

# Решение уравнения
solutions = solve(eq, m1)
possible_messages = []

# Проверка решений
for m1_sol in solutions:
    if m1_sol.is_integer and 0 < m1_sol < n:
        m2_sol = m1_sol + 1
        possible_messages.append((int(m1_sol), int(m2_sol)))

# Функция преобразования числа в байтовый вид.
def int_to_bytes(m):
    # Определяем минимальное число байт для представления числа
    byte_length = (m.bit_length() + 7) // 8
    return m.to_bytes(byte_length, byteorder='big')

# Декодирование сообщений
decoded_messages = [(int_to_bytes(m1), int_to_bytes(m2)) for m1, m2 in possible_messages]

# Вывод результата
for m1_dec, m2_dec in decoded_messages:
    print("Расшифрованное сообщение 1:", m1_dec.decode())
    print("Расшифрованное сообщение 2:", m2_dec.decode())
