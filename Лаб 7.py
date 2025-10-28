import string

def Open(file_name, mode):
    try:
        file = open(file_name, mode, encoding="utf-8")
    except:
        print("Файл", file_name, "не вдалося відкрити!")
        return None
    else:
        print("Файл", file_name, "успішно відкрито!")
        return file


# --- а) створення файла TF4_1 ---
file1_name = "TF4_1.txt"
file2_name = "TF4_2.txt"

file_1_w = Open(file1_name, "w")
if file_1_w is not None:
    file_1_w.write("Привіт! Це тестовий файл. У ньому є різні слова: кіт, собака, Python, день, ранок, ніч.")
    print("Інформацію успішно записано у TF4_1.txt.")
    file_1_w.close()
    print("Файл TF4_1.txt закрито.")


# --- б) аналіз файлу TF4_1 ---
file_1_r = Open(file1_name, "r")
file_2_w = Open(file2_name, "w")

if file_1_r is not None and file_2_w is not None:
    text = file_1_r.read()
    # Видаляємо розділові знаки
    for ch in string.punctuation + "«»–…":
        text = text.replace(ch, "")
    words = text.split()

    # Підрахунок кількості слів за довжиною
    counts = {}
    for word in words:
        l = len(word)
        if l <= 16:
            counts[l] = counts.get(l, 0) + 1

    # Запис у TF4_2
    for length in sorted(counts.keys()):
        file_2_w.write(f"Слів із {length} символами: {counts[length]}\n")

    file_1_r.close()
    file_2_w.close()
    print("Файли TF4_1 і TF4_2 закрито.")


# --- в) вивід вмісту TF4_2 ---
file_3_r = Open(file2_name, "r")
if file_3_r is not None:
    print("\nРезультат аналізу:")
    for line in file_3_r:
        print(line.strip())
    file_3_r.close()
    print("Файл TF4_2.txt закрито.")
