from .metric_base import MetricBase

class CountryMetric(MetricBase):
    def __init__(self):
        super().__init__("Country")

    def add_entry(self, entry):
        self.counter[entry.country] += 1
