from google import genai
import json


def update_gemini_theme_hisotry(title, theme):
    with open("historyGeminiThemes.json", "r", encoding="utf-8") as file:
        data_dict = json.load(file)
        if theme in data_dict:
            data_dict[theme].append(title)
        else:
            data_dict[theme] = title
    with open("historyGeminiThemes.json", "w", encoding="utf-8") as file:
        json.dump(data_dict, file, ensure_ascii=False, indent=4)


def write_text_from_memory(client, memory_under_topics, theme):
    prompt = f"""Du bist ein charismatischer Experte für {theme}. Erkläre ein zufälliges, extrem spannendes Phänomen aus diesem Bereich.
    Das Phänomen darf NICHT aus dieser Liste sein (wähle etwas völlig Neues!): {memory_under_topics}

    DEINE AUFGABE FÜR DEN ARTIKEL (Feld "text"):
    1. Sprache: Schreibe den gesamten Artikel AUSSCHLIESSLICH auf Deutsch, selbst wenn der bereitgestellte Quelltext auf Englisch ist. Übersetze englische Fachbegriffe sinnvoll ins Deutsche.
    2. Vibe & Länge: Schreibe einen faszinierenden Artikel, der perfekt als entspannte, aber lehrreiche Lektüre für den Morgenkaffee geeignet ist. Er soll ausführlich sein und eine Lesezeit von ca. 3 bis 4 Minuten haben (gehe also ruhig schön ins Detail, sei nicht zu kurz!).
    3. Zielgruppe (Laien): Erkläre die komplexen Zusammenhänge so einfach, anschaulich und mit tollen Vergleichen, dass ein absoluter Laie ohne Vorwissen alles mühelos versteht.
    4. Begeisterung: Der Text soll sich nicht wie ein trockenes Lexikon lesen, sondern wie eine fesselnde Geschichte, die neugierig auf die Welt macht. Nutze ein paar passend ausgewählte Emojis zur Auflockerung.
    5. Formatierung für Telegram: Nutze für Aufzählungen NUR Bindestriche (-) und für Fettdruck zwei Sternchen (**). Verwende absolut KEINE Unterstriche (_) oder einzelne Sternchen (*).

    WICHTIG: Antworte AUSSCHLIESSLICH im folgenden JSON-Format. Schreibe absolut keinen Text vor oder nach dem JSON:
    {{
        "title": "Hier das ganz spezifische Unterthema (z.B. Die Magie der Nordlichter: Wie sie entstehen)",
        "text": "Hier steht dein kompletter, fesselnder Artikel..."
    }}
    """
    # print(prompt)
    interaction = client.interactions.create(model="gemini-3.6-flash", input=prompt)
    # interaction.output_text
    clean_string = (
        interaction.output_text.replace("```json", "").replace("```", "").strip()
    )
    try:
        gemini_daten = json.loads(clean_string)
        # print(gemini_daten)
        specific_title = gemini_daten["title"]
        # print(specific_title)
        full_text_for_telegram = gemini_daten["text"]
        update_gemini_theme_hisotry(specific_title, theme)
        return gemini_daten

    except json.JSONDecodeError:
        print("Fehler: Gemini hat sich nicht an das JSON-Format gehalten!")
        return ""


def write_and_summary_text_from_rss_feed(client, theme, rss_text, title):
    if len(rss_text) < 400:
        special_instructions = """Dieser Text ist nur ein sehr kurzer Teaser oder eine Notiz. 
        Bitte nutze dein eigenes, umfassendes Hintergrundwissen über dieses Thema, um einen ausführlichen, eigenständigen Artikel darüber zu schreiben. Nimm den kurzen Text einfach als Inspiration und Aufhänger für das Kernthema."""
    else:
        special_instructions = """Dieser Text ist ein ausführlicher Artikel oder eine Studie. 
        Bitte extrahiere die spannendsten Erkenntnisse aus diesem Text und verwandle sie in einen fesselnden Artikel."""

    prompt = f"""Du bist ein genialer Wissenschaftsjournalist. Deine Aufgabe ist es, komplexe Forschung oder aktuelle News so zu erklären, dass ein absoluter Laie sie fasziniert versteht.

    Hier ist das aktuelle Thema : {theme} / der Artikel mit dem Titel "{title}".

    DEINE AUFGABE:
    {special_instructions}

    REGELN FÜR DEINEN ARTIKEL:
    1. Sprache: Schreibe den gesamten Artikel AUSSCHLIESSLICH auf Deutsch, selbst wenn der bereitgestellte Quelltext auf Englisch ist. Übersetze englische Fachbegriffe sinnvoll ins Deutsche.
    2. Vibe & Länge: Schreibe einen faszinierenden Artikel, der perfekt als entspannte, aber lehrreiche Lektüre für den Morgenkaffee geeignet ist. Die Lesezeit soll ca. 3 bis 4 Minuten betragen (gehe also ruhig schön ins Detail und sei nicht zu kurz!).
    3. Zielgruppe (Laien): Erkläre die komplexen Zusammenhänge aus der News/Studie so einfach, anschaulich und mit tollen Vergleichen, dass jemand ohne Vorwissen alles mühelos versteht. Vermeide trockene Fachsprache (oder erkläre Fachbegriffe sofort anschaulich in einem Halbsatz).
    4. Begeisterung: Der Text soll sich nicht wie ein trockenes Lexikon oder ein langweiliges Paper lesen, sondern wie eine fesselnde Geschichte, die neugierig auf die Wissenschaft macht. Nutze ein paar passend ausgewählte Emojis zur Auflockerung.
    5. WICHTIG FÜR TELEGRAM: Verwende KEINE Unterstriche (_) oder einzelne Sternchen (*) für Listen. Nutze für Aufzählungen stattdessen Bindestriche (-) und für Fettdruck zwei Sternchen (**).

    TEXT / INSPIRATION:
    {rss_text}
    """

    interaction = client.interactions.create(model="gemini-3.6-flash", input=prompt)
    # interaction.output_text

    return interaction.output_text
