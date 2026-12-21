from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.storage = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.storage[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        working_arr = self.storage[key]
        l,r = 0, len(working_arr)-1
        smallest = ""
        while l<= r:
            m = (r-l)//2 + l
            if working_arr[m][0] == timestamp:
                return working_arr[m][1]
            elif working_arr[m][0] > timestamp:
                r = m -1
            else:
                smallest = working_arr[m][1]
                l = m + 1
        return smallest
 
