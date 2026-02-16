from .metric_base import MetricBase

class BrowserMetric(MetricBase):
    def __init__(self):
        super().__init__("Browser")

    def add_entry(self, entry):
        self.counter[entry.browser] += 1
