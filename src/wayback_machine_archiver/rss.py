from __future__ import annotations

import logging
import xml.etree.ElementTree as ET
from xml.etree.ElementTree import ParseError

import requests

from .sitemaps import download_remote_sitemap, load_local_sitemap, sitemap_is_local

__all__ = ["process_rss"]


def extract_urls_from_rss(rss_bytes: bytes) -> set[str]:
    """Parse RSS XML bytes and extract URLs from <item><link>."""
    root = ET.fromstring(rss_bytes)

    # RSS 2.0: items are under <channel>, which is under <rss>
    # The provided example starts with <channel>, but ET.fromstring handles it
    # regardless of whether it's the root or nested.
    items = root.findall(".//item")
    urls = set()
    for item in items:
        link_node = item.find("link")
        if link_node is not None and link_node.text:
            urls.add(link_node.text.strip())

    return urls


def process_rss(
    rss_urls: list[str],
    session: requests.Session,
) -> set[str]:
    """
    Given a list of RSS URLs, downloads/loads them and returns a set of all unique URLs found.
    """
    all_urls: set[str] = set()
    for rss_url in rss_urls:
        try:
            if sitemap_is_local(rss_url):
                logging.debug("The RSS feed '%s' is local.", rss_url)
                rss_xml = load_local_sitemap(rss_url)
            else:
                logging.debug("The RSS feed '%s' is remote.", rss_url)
                rss_xml = download_remote_sitemap(rss_url, session)

            extracted_urls = extract_urls_from_rss(rss_xml)
            all_urls.update(extracted_urls)
        except ParseError:
            logging.error(
                "Failed to parse RSS from '%s'. The content is not valid XML. Skipping this RSS feed.",
                rss_url,
            )
        except (requests.exceptions.RequestException, OSError) as e:
            logging.error(
                "An error occurred while processing RSS feed '%s': %s. Skipping.",
                rss_url,
                e,
            )
    return all_urls
