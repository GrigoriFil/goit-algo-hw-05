import timeit

def build_shift_table(pattern):
    """Створення таблиці зсувів для алгоритму Боєра-Мура."""
    table = {}
    length = len(pattern)
    for i in range(length - 1):
        table[pattern[i]] = length - 1 - i
    return table

def boyer_moore_search(text, pattern):
    """Алгоритм пошуку підрядка Боєра-Мура."""
    shift_table = build_shift_table(pattern)
    M = len(pattern)
    N = len(text)
    i = 0
    while i <= N - M:
        j = M - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        
        shift = shift_table.get(text[i + M - 1], M)
        i += shift
    return -1

def compute_lps(pattern):
    """Обчислення префікс-функції (LPS) для КМП."""
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    """Алгоритм пошуку Кнута-Морріса-Пратта."""
    M = len(pattern)
    N = len(text)
    lps = compute_lps(pattern)
    i = j = 0
    while i < N:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == M:
            return i - j
        elif i < N and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

def rabin_karp_search(text, pattern):
    """Алгоритм пошуку Рабіна-Карпа."""
    M = len(pattern)
    N = len(text)
    if M > N:
        return -1
    
    base = 256
    modulus = 101
    p_hash = 0
    t_hash = 0
    h = 1

    for i in range(M - 1):
        h = (h * base) % modulus

    for i in range(M):
        p_hash = (base * p_hash + ord(pattern[i])) % modulus
        t_hash = (base * t_hash + ord(text[i])) % modulus

    for i in range(N - M + 1):
        if p_hash == t_hash:
            if text[i:i + M] == pattern:
                return i
        
        if i < N - M:
            t_hash = (base * (t_hash - ord(text[i]) * h) + ord(text[i + M])) % modulus
            if t_hash < 0:
                t_hash += modulus
    return -1


def read_file(filename):
    """Зчитування вмісту файлу."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Помилка: Файл '{filename}' не знайдено.")
        return None

def measure_time(algorithm, text, pattern, iterations=100):
    """Вимірювання часу виконання алгоритму."""
    timer = timeit.timeit(lambda: algorithm(text, pattern), number=iterations)
    return timer

if __name__ == "__main__":
    file1_name = "стаття 1.txt"
    file2_name = "стаття 2 (1).txt"

    text1 = read_file(file1_name)
    text2 = read_file(file2_name)

    algorithms = [
        ("Boyer-Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin-Karp", rabin_karp_search)
    ]

    print(f"{'Algorithm':<15} | {'Text':<10} | {'Pattern Type':<15} | {'Time (sec)':<15}")
    print("-" * 65)

    # --- Тест 1: Стаття 1 ---
    if text1:
        existing_pattern = "алгоритми"
        fake_pattern = "кіберпанк_2077"
        
        for name, func in algorithms:
            time_exist = measure_time(func, text1, existing_pattern)
            time_fake = measure_time(func, text1, fake_pattern)
            
            print(f"{name:<15} | Text 1     | Existing        | {time_exist:.5f}")
            print(f"{name:<15} | Text 1     | Fake            | {time_fake:.5f}")
        print("-" * 65)

    # --- Тест 2: Стаття 2 ---
    if text2:
        existing_pattern = "рекомендаційні системи"
        fake_pattern = "штучний_інтелект_в_медицині"

        for name, func in algorithms:
            time_exist = measure_time(func, text2, existing_pattern)
            time_fake = measure_time(func, text2, fake_pattern)
            
            print(f"{name:<15} | Text 2     | Existing        | {time_exist:.5f}")
            print(f"{name:<15} | Text 2     | Fake            | {time_fake:.5f}")