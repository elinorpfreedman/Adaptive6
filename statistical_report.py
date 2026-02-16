from processing.log_reader import ApacheLogReader
from metrics.country import CountryMetric
from metrics.os import OSMetric
from metrics.browser import BrowserMetric

GEOIP_DB = r"GeoLite2-Country.mmdb"
LOG_FILE = r"apache_log.txt"

reader = ApacheLogReader(LOG_FILE, GEOIP_DB)

# Instantiate metrics
metrics = [
    CountryMetric(),
    OSMetric(),
    BrowserMetric()
]

# Feed entries to metrics
for entry in reader.read_entries():
    for metric in metrics:
        metric.add_entry(entry)

# Print report
for metric in metrics:
    print(f"{metric.name}:")
    for line in metric.report():
        print(line)
    print()
