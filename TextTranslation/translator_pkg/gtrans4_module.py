from googletrans import Translator, LANGUAGES
import asyncio

translator = Translator()


async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = await translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Помилка: {e}"


async def LangDetect(text: str, set: str = "all") -> str:
    try:
        result = await translator.detect(text)

        if set == "lang":
            return result.lang
        elif set == "confidence":
            return str(result.confidence)
        else:
            return f"Мова: {result.lang}, Confidence: {result.confidence}"

    except Exception as e:
        return f"Помилка: {e}"


async def CodeLang(lang: str) -> str:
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


async def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        rows = []

        for code, name in LANGUAGES.items():
            translated = ""

            if text:
                try:
                    result = await translator.translate(text, dest=code)
                    translated = result.text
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