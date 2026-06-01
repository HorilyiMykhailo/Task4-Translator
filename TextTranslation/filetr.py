import json
import os
import re

from translator_pkg.deep_module import TransLate, LangDetect

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

with open(CONFIG_PATH, "r", encoding="utf-8") as cfg:
    config = json.load(cfg)

file_name = config["file_name"]
dest_language = config["dest_language"]
module_name = config["module"]
output = config["output"]
sentence_limit = config["sentences"]

TEXT_PATH = os.path.join(BASE_DIR, file_name)

if not os.path.exists(TEXT_PATH):
    print("Файл не знайдено")
    exit()

size = os.path.getsize(TEXT_PATH)

with open(TEXT_PATH, "r", encoding="utf-8") as f:
    content = f.read()

symbols = len(content)

sentences = re.split(r"[.!?]+", content)
sentences = [s.strip() for s in sentences if s.strip()]

language = LangDetect(content, "lang")

print(f"Файл: {file_name}")
print(f"Розмір: {size} байт")
print(f"Кількість символів: {symbols}")
print(f"Кількість речень: {len(sentences)}")
print(f"Мова тексту: {language}")

selected_text = ". ".join(sentences[:sentence_limit])

translated = TransLate(selected_text, "auto", dest_language)

if output == "screen":
    print("\nМова перекладу:", dest_language)
    print("Модуль:", module_name)
    print("\nПереклад:")
    print(translated)

else:
    out_file = f"{os.path.splitext(file_name)[0]}_{dest_language}.txt"
    out_path = os.path.join(BASE_DIR, out_file)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(translated)

    print("Ok")