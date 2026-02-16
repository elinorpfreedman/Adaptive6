from dataclasses import dataclass

@dataclass
class LogEntry:
    country: str
    os: str
    browser: str