from translator_pkg.gtrans3_module import *

text = "Добрий день"

print("Оригінальний текст:", text)
print("Переклад:", TransLate(text, 'uk', 'en'))
print("Визначення мови:", LangDetect(text))
print("Назва мови для коду 'uk':", CodeLang('uk'))
print("Код мови для 'english':", CodeLang('english'))

LanguageList('screen', text)