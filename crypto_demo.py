import base64
import hashlib

text = "Учебный проект"
encoded = base64.b64encode(text.encode("utf-8")).decode("ascii")
decoded = base64.b64decode(encoded.encode("ascii")).decode("utf-8")
print("Исходная строка:", text)
print("Base64:", encoded)
print("Восстановлено:", decoded)

with open("example.txt", "w", encoding="utf-8") as f:
    f.write("Тестовый файл для проверки целостности.")

def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

print("SHA-256 до изменения:   ", sha256_file("example.txt"))

with open("example.txt", "w", encoding="utf-8") as f:
    f.write("Тестовый файл для проверки целостности!")

print("SHA-256 после изменения:", sha256_file("example.txt"))
