class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums))]
        counts = Counter(nums)

        for num, count in counts.items():
            buckets[count - 1].append(num)

        res = []
        for bucket in buckets[::-1]:
            res += bucket

            if len(res) == k:
                break            

        return res
        