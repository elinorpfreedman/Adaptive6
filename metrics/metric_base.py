from collections import Counter
from typing import List

class MetricBase:
    def __init__(self, name: str):
        self.name = name
        self.counter = Counter()

    def add_entry(self, entry):
        raise NotImplementedError

    def report(self) -> List[str]:
        total = sum(self.counter.values())
        if total == 0:
            return []
        result = []
        for key, count in self.counter.most_common():
            percentage = (count / total) * 100
            result.append(f"{key} {percentage:.2f}%")
        return result
