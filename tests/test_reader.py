import os
from processing.log_reader import ApacheLogReader
from processing.log_entry import LogEntry

GEOIP_DB = r"C:\Users\Elino\OneDrive\Documents\Projects\Adpative\GeoLite2-Country.mmdb"
TEST_LOG_FILE = r"C:\Users\Elino\OneDrive\Documents\Projects\Adpative\tests\sample_log.txt"

def setup_sample_log():
    # create a small sample log file
    sample_lines = [
        '83.149.9.216 - - [17/May/2015:10:05:03 +0000] "GET /index.html HTTP/1.1" 200 3478 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/32.0.1700.77 Safari/537.36"',
        '1.2.3.4 - - [17/May/2015:10:06:03 +0000] "GET /home HTTP/1.1" 404 512 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.85 Safari/537.36"',
        'invalid log line that should be skipped'
    ]
    with open(TEST_LOG_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(sample_lines))

def test_reader_yields_entries():
    setup_sample_log()
    reader = ApacheLogReader(TEST_LOG_FILE, GEOIP_DB)
    entries = list(reader.read_entries())
    assert len(entries) == 2  # invalid line should be skipped
    for entry in entries:
        assert isinstance(entry, LogEntry)
        assert entry.country != ""  # must produce some country
        assert entry.os != ""
        assert entry.browser != ""
