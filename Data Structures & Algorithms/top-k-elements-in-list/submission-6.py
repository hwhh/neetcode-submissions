class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        largest = 0

        for n in nums:
            counts[n] = counts.get(n, 0) + 1
            largest = max(largest, counts[n])

        buckets = [[] for _ in range(largest)]

        for num, freq in counts.items():
            buckets[freq - 1].append(num)

        ans = []

        for i in range(largest - 1, -1, -1):
            for num in buckets[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans
