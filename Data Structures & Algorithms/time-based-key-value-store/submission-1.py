class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.map:
            self.map[key].append((timestamp, value))
        else: 
            self.map[key] = [(timestamp, value)]
        

    # timestamp_prev <= timestamp
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map: 
            return ""
        
        vals = self.map[key]
        lo, hi = 0, len(self.map[key]) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if vals[mid][0] <= timestamp:
                lo = mid 
            else: 
                hi = mid - 1
        return vals[lo][1] if vals[lo][0] <= timestamp else ""

        
        
        
