import asyncio
from translator_pkg.gtrans4_module import *

print("Старт програми")
async def main():
    text = "Добрий день"

    print("Оригінальний текст:", text)
    print("Переклад:", await TransLate(text, 'uk', 'en'))
    print("Визначення мови:", await LangDetect(text))
    print("Назва мови для коду 'uk':", await CodeLang('uk'))
    print("Код мови для 'english':", await CodeLang('english'))

    await LanguageList('screen', text)


asyncio.run(main())