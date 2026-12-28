
class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        total = 0
        n = len(nums)

        for i in range(n):
            freq = {}

            for j in range(i, n):
                freq[nums[j]] = 1

                count = len(freq)
                total += count ** 2

        return total
