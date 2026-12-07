class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        output = [None] * (len(nums) + 1)
        for key in counts.keys():
            count = counts[key]
            if output[count] is None:
                output[count] = [key]
            else:
                output[count].append(key)

        most_feq = []
        for i in range(len(output) - 1, -1, -1):
            if output[i] is not None:
                most_feq.extend(output[i])
            if len(most_feq) >= k:
                break

        return most_feq[:k]
