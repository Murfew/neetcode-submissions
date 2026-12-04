class TimeMap:

    def __init__(self):
        self.time_map = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        mapped = self.time_map[key]
        res = ""

        l, r = 0, len(mapped) - 1
        while l <= r:
            m = (l + r) // 2
            v, t = mapped[m]

            if t == timestamp:
                res = mapped[m][0]
                break
            
            if t > timestamp:
                r = m - 1
            else:
                res = mapped[m][0]
                l = m + 1
        return res
        
