import feedparser
import os
import json
import random
import trafilatura


def get_articles_from_feed(rss_url):
    feed = feedparser.parse(rss_url)
    # for entry in feed.entries:
    #    print(entry.title)
    return feed.entries
    # print(feed.entries)
    # print(feed)


def choose_article_from_feed(feed_entries, theme):
    with open("historyRssFeeds.json", "r", encoding="utf-8") as file:
        data_dict = json.load(file)
    if theme in data_dict:
        titles_for_theme = data_dict[theme]
    else:
        titles_for_theme = []
    titles_from_feed = [item["title"] for item in feed_entries]
    # print("--------------------------------------------------")
    # print(titlesFromFeed)
    # print("--------------------------------------------------")
    result = [item for item in titles_from_feed if item not in set(titles_for_theme)]
    name_of_random_article = random.choice(result)
    result_from_feedEntries = next(
        (obj for obj in feed_entries if obj["title"] == name_of_random_article), None
    )
    # print(name_of_random_article)
    # print("--------------------------------------------------")
    # print(result_from_feedEntries)
    return result_from_feedEntries
    # return data_dict[theme][name_of_random_article]
    # print(result)


def update_feed_history(title_article, theme):
    with open("historyRssFeeds.json", "r", encoding="utf-8") as file:
        data_dict = json.load(file)
        if theme in data_dict:
            data_dict[theme].append(title_article)
        else:
            data_dict[theme] = [title_article]
        # print(data_dict[theme])
        # print(data_dict)
    with open("historyRssFeeds.json", "w", encoding="utf-8") as file:
        json.dump(data_dict, file, ensure_ascii=False, indent=4)
    # print(data_dict)


def get_full_text_with_web_scraping(feed):
    article_url = feed["link"]
    # print(article_url)
    downloaded = trafilatura.fetch_url(article_url)
    full_text = trafilatura.extract(downloaded)
    # print(full_text)
    return full_text
