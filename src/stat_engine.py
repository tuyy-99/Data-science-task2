import math
from collections import Counter


class StatEngine:
    def __init__(self, data):
        if not data:
            raise ValueError("Data cannot be empty.")

        self.data = [x for x in data if isinstance(x, (int, float))]

        if not self.data:
            raise TypeError("No valid numeric data found.")

    def get_mean(self):
        return sum(self.data) / len(self.data)

    def get_median(self):
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2

        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return sorted_data[mid]

    def get_mode(self):
        freq = Counter(self.data)
        max_count = max(freq.values())

        if max_count == 1:
            return "All values are unique"

        return [k for k, v in freq.items() if v == max_count]

    def get_variance(self, is_sample=True):
        mean = self.get_mean()
        squared_diff = [(x - mean) ** 2 for x in self.data]

        denominator = len(self.data) - 1 if is_sample else len(self.data)

        if denominator == 0:
            return 0

        return sum(squared_diff) / denominator

    def get_standard_deviation(self, is_sample=True):
        return math.sqrt(self.get_variance(is_sample))

    def get_outliers(self, threshold=2):
        mean = self.get_mean()
        std = self.get_standard_deviation()

        return [
            x for x in self.data
            if abs(x - mean) > threshold * std
        ]