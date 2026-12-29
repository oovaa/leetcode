class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        return sum([nums[n]] * nums[n + 1] for n in range(0, len(nums), 2))
        # ans = []
        # i = 0
        # while i + 1 < len(nums):
        #     freq = nums[i]
        #     val = nums[i + 1]
        #     ans += [val] * freq
        #     i += 2
        #
        # return ans


nums = [1, 2, 3, 4]
print(Solution().decompressRLElist(nums))
