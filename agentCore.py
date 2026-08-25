from dotenv import load_dotenv
from google import genai
import os

from decisionMaker import (
    random_between_kI_and_rss_feed,
    random_between_themes_for_ki,
    random_between_themes_for_rss,
    get_the_under_topics_from_file_for_theme,
)

from rssReader import (
    get_articles_from_feed,
    choose_article_from_feed,
    get_full_text_with_web_scraping,
    update_feed_history,
)
from myModules import Source

from geminiApiCreateText import (
    write_text_from_memory,
    write_and_summary_text_from_rss_feed,
)

from createAudio import clean_text_for_tts, create_tts_audio_from_clean_text

load_dotenv()
API_KEY = os.getenv("API_KEY")
client = genai.Client(api_key=API_KEY)


def get_text():
    get_choice = random_between_kI_and_rss_feed()
    if get_choice == Source.GEMINI:
        print("gemini")
        data = get_gemini_text()
        final_text = f"🧠 **{data['title']}**\n\n{data['text']}"
        return final_text
    elif get_choice == Source.RSS:
        print("rss")
        return get_rss_text()


def get_gemini_text():
    print("gemini")
    theme = random_between_themes_for_ki()
    print(theme)
    memory_under_topics = get_the_under_topics_from_file_for_theme(theme)
    gemini_return = write_text_from_memory(client, memory_under_topics, theme)
    # print(gemini_return["title"])
    # print(gemini_return["text"])
    # print(gemini_return)
    return gemini_return


def get_rss_text():
    print("Rss")
    theme_theme_and_source = random_between_themes_for_rss()
    print(theme_theme_and_source)
    feed_entries = get_articles_from_feed(theme_theme_and_source["source"])
    chosen_article = choose_article_from_feed(
        feed_entries, theme_theme_and_source["theme"]
    )
    print(chosen_article["title"])
    update_feed_history(chosen_article["title"], theme_theme_and_source["theme"])
    full_text = get_full_text_with_web_scraping(chosen_article)
    gemini_return = write_and_summary_text_from_rss_feed(
        client, theme_theme_and_source["theme"], full_text, chosen_article["title"]
    )
    # print(gemini_return)
    return gemini_return


def get_tts(text):
    cleanText = clean_text_for_tts(text)
    audioName = create_tts_audio_from_clean_text(cleanText, "de")
    return audioName


def delete_tts(audioFile):
    os.remove(audioFile)
