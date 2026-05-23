import requests
import requests_mock
from wayback_machine_archiver.rss import process_rss

def test_process_rss_remote():
    RSS_URL = "https://example.com/rss.xml"
    RSS_CONTENT = """<channel>
        <item><link>https://example.com/1</link></item>
        <item><link>https://example.com/2</link></item>
    </channel>""".encode("utf-8")

    with requests_mock.Mocker() as m:
        m.get(RSS_URL, content=RSS_CONTENT)
        session = requests.Session()
        urls = process_rss([RSS_URL], session)

        assert urls == {"https://example.com/1", "https://example.com/2"}

def test_process_rss_local(tmp_path):
    rss_file = tmp_path / "rss.xml"
    rss_file.write_text("""<channel>
        <item><link>https://example.com/local/1</link></item>
    </channel>""", encoding="utf-8")

    rss_url = f"file://{rss_file}"
    session = requests.Session()
    urls = process_rss([rss_url], session)

    assert urls == {"https://example.com/local/1"}
