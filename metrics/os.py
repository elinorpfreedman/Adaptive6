from .metric_base import MetricBase

class OSMetric(MetricBase):
    def __init__(self):
        super().__init__("OS")

    def add_entry(self, entry):
        self.counter[entry.os] += 1
