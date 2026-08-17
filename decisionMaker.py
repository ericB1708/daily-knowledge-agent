import random
import json

from myModules import Source


def random_between_kI_and_rss_feed():
    """specifies the source to be used"""
    source_list = list(Source)
    random_source = random.choice(source_list)
    # print(random_source)
    return random_source


def random_between_themes_for_ki():
    """If the source is supposed to be Ki, then the theme is generated randomly based on that"""
    with open("themes.json", "r", encoding="utf-8") as file:
        data_list = json.load(file)
    random_theme = random.choice(data_list)
    # print(random_theme)
    return random_theme


def random_between_themes_for_rss():
    """If the source is to be a paper, then a topic is selected from among the topics listed under “Topics,” and a random source is chosen from that topic, since many topics may have different sources."""
    with open("themesRss.json", "r", encoding="utf-8") as file:
        data_dict = json.load(file)
        # print(data_dict)
    available_themes = list(data_dict.keys())
    random_theme = random.choice(available_themes)
    random_source = random.choice(data_dict[random_theme])
    return {"theme": random_theme, "source": random_source}


def get_the_under_topics_from_file_for_theme(theme):
    with open("historyGeminiThemes.json", "r", encoding="utf-8") as file:
        data_dict = json.load(file)
        if theme in data_dict:
            titles_from_theme = data_dict[theme]
            # print(titles_from_theme)
            return titles_from_theme
        else:
            return []
