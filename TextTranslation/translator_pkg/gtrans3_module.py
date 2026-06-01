import sys
from googletrans import Translator, LANGUAGES

if sys.version_info >= (3, 13):
    raise Exception("googletrans==3.1.0a0 не підтримує Python 3.13+")

translator = Translator()


def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Помилка: {e}"



def LangDetect(text: str, set: str = "all") -> str:
    try:
        result = translator.detect(text)

        if set == "lang":
            return result.lang
        elif set == "confidence":
            return str(result.confidence)
        else:
            return f"Мова: {result.lang}, Confidence: {result.confidence}"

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
                    translated = translator.translate(text, dest=code).text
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