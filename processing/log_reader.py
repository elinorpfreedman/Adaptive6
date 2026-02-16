from processing.parser import ApacheLogParser
from processing.log_entry import LogEntry

class ApacheLogReader:
    def __init__(self, log_file_path: str, geoip_db_path: str):
        self.log_file_path = log_file_path
        self.parser = ApacheLogParser(geoip_db_path)

    def read_entries(self):
        with open(self.log_file_path, "r", encoding="utf-8") as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue  # skip empty lines
                try:
                    entry = self.parser.parse_line(line)
                    yield entry
                except Exception as e:
                    #print(f"Warning: failed to parse line {line_number}: {e}")
                    continue
