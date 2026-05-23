# -*- coding: UTF-8 -*-
from __future__ import unicode_literals
from wayback_machine_archiver.rss import extract_urls_from_rss


def test_rss_extraction():
    RSS = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
<title>Yahoo!ニュース・トピックス - 主要</title>
<link>https://news.yahoo.co.jp/topics/top-picks?source=rss</link>
<item>
<title>赤沢経産相 中国商務相と立ち話</title>
<link>https://news.yahoo.co.jp/pickup/6581418?source=rss</link>
<pubDate>Sat, 23 May 2026 12:12:14 GMT</pubDate>
</item>
<item>
<title>Second Item</title>
<link> https://example.com/item2 </link>
</item>
</channel>
</rss>
    """.encode("UTF-8")

    URLS = {
        "https://news.yahoo.co.jp/pickup/6581418?source=rss",
        "https://example.com/item2",
    }

    assert extract_urls_from_rss(RSS) == URLS

def test_rss_extraction_no_rss_tag():
    # Test with the format provided in the prompt which starts with <channel>
    RSS = """<channel>
<title>Yahoo!ニュース・トピックス - 主要</title>
<item>
<title>赤沢経産相 中国商務相と立ち話</title>
<link>https://news.yahoo.co.jp/pickup/6581418?source=rss</link>
</item>
</channel>
    """.encode("UTF-8")

    URLS = {
        "https://news.yahoo.co.jp/pickup/6581418?source=rss",
    }

    assert extract_urls_from_rss(RSS) == URLS
