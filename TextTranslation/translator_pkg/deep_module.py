from deep_translator import GoogleTranslator
from langdetect import detect
from googletrans import LANGUAGES



def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = GoogleTranslator(source=scr, target=dest).translate(text)
        return result
    except Exception as e:
        return f"Помилка: {e}"



def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)

        if set == "lang":
            return lang
        elif set == "confidence":
            return "Confidence недоступний"
        else:
            return f"Мова: {lang}"

    except Exception as e:
        return f"Помилка: {e}"



def CodeLang(lang: str) -> str:
    try:
        lang = lang.lower()

        for code, name in LANGUAGES.items():
            if lang == code:
                return name
            if lang == name.lower():
                return code

        return "Мову не знайдено"

    except Exception as e:
        return f"Помилка: {e}"



def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        rows = []

        for code, name in LANGUAGES.items():
            translated = ""

            if text:
                try:
                    translated = GoogleTranslator(source='auto', target=code).translate(text)
                except:
                    translated = "Error"

            rows.append(f"{code:<10}{name:<25}{translated}")

        header = f"{'CODE':<10}{'LANGUAGE':<25}TRANSLATION\n"
        table = header + "\n".join(rows)

        if out == "file":
            with open("languages.txt", "w", encoding="utf-8") as f:
                f.write(table)
        else:
            print(table)

        return "Ok"

    except Exception as e:
        return f"Помилка: {e}"