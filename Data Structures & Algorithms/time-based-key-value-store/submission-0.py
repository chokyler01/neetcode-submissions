class TimeMap:
    def __init__(self):
        # Dictionary mapping a key to a list of [value, timestamp] pairs
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        # Since timestamps are strictly increasing, appending naturally keeps the list sorted
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.store.get(key, [])
        
        # Binary search to find the closest timestamp <= target timestamp
        left, right = 0, len(values) - 1
        
        while left <= right:
            mid = (left + right) // 2
            
            if values[mid][1] <= timestamp:
                # This is a valid timestamp. Save the value, but check right for a closer one.
                res = values[mid][0]
                left = mid + 1
            else:
                # Timestamp is too large, search left.
                right = mid - 1
                
        return res