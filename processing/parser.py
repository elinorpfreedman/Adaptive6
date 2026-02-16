from processing.log_entry import LogEntry
import re
import geoip2.database
from user_agents import parse as ua_parse

class ApacheLogParser:
    def __init__(self, geoip_db_path: str):
        self.geo_reader = geoip2.database.Reader(geoip_db_path)
        # AI helped me with regex
        self.log_pattern = re.compile(
    r'^(?P<ip>\S+) - - \[(?P<date>.*?)\] '
    r'"(?P<method>\S+) (?P<path>\S+) \S+" '
    r'\d+ (\d+|-) '
    r'".*?" "(?P<user_agent>.*?)"$'
)


    def parse_line(self, line: str) -> LogEntry:
        match = self.log_pattern.match(line)
        if not match:
            raise ValueError(f"Cannot parse log line: {line}")

        ip = match.group("ip")
        user_agent_str = match.group("user_agent")
        try:
            country = self.geo_reader.country(ip).country.name
        except:
            country = "Unknown"

        ua = ua_parse(user_agent_str)
        os = ua.os.family or "Unknown"
        browser = ua.browser.family or "Unknown"

        return LogEntry(country=country, os=os, browser=browser)
