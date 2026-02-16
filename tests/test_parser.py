import pytest
from processing.parser import ApacheLogParser, LogEntry
from dataclasses import dataclass

entry = LogEntry(country="United States", os="Windows", browser="Chrome")
assert entry.country == "United States"
assert entry.os == "Windows"
assert entry.browser == "Chrome"

GEOIP_DB = "C:/Users/Elino/OneDrive/Documents/Projects/Adpative/GeoLite2-Country.mmdb"


def test_parse_line():
    parser = ApacheLogParser(GEOIP_DB)

    log_line = '83.149.9.216 - - [17/May/2015:10:05:03 +0000] "GET /index.html HTTP/1.1" 200 3478 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/32.0.1700.77 Safari/537.36"'

    entry = parser.parse_line(log_line)
    assert isinstance(entry, LogEntry)
    assert entry.country != ""
    assert entry.os == "Mac OS X"
    assert entry.browser == "Chrome"
