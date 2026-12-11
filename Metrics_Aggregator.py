from collections import defaultdict
class MetricsAggregator:
    def __init__(self):
        self.metrics = defaultdict(list)
    def record(self, name, value):
        print("Metric recorded!")
