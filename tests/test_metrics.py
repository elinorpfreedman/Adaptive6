import pytest
from processing.log_entry import LogEntry
from metrics.country import CountryMetric
from metrics.os import OSMetric
from metrics.browser import BrowserMetric

def test_metrics():
    entries = [
        LogEntry("US", "Windows", "Chrome"),
        LogEntry("US", "Mac OS X", "Safari"),
        LogEntry("Canada", "Windows", "Edge"),
    ]

    # Country metric
    country_metric = CountryMetric()
    for e in entries:
        country_metric.add_entry(e)
    report = country_metric.report()
    assert report[0].startswith("US")
    assert report[1].startswith("Canada")

    # OS metric
    os_metric = OSMetric()
    for e in entries:
        os_metric.add_entry(e)
    report = os_metric.report()
    assert "Windows" in report[0]
    assert "Mac OS X" in report[1]

    # Browser metric
    browser_metric = BrowserMetric()
    for e in entries:
        browser_metric.add_entry(e)
    report = browser_metric.report()
    assert "Chrome" in report[0]
    assert "Safari" in report[1]
