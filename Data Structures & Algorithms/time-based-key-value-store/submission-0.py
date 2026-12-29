class TimeMap:

    def __init__(self):
        self.timeMap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeMap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timeMap:
            return ""

        values = self.timeMap[key]
        l, r = 0, len(values) - 1

        if values[l][1] > timestamp:
            return ""

        res = values[l]

        while l <= r:
            mid = (l + r) // 2

            if values[mid][1] == timestamp:
                return values[mid][0]
            elif values[mid][1] > timestamp:
                r = mid - 1
            else:
                res = values[mid]                    
                l = mid + 1
    
        return res[0]
        
