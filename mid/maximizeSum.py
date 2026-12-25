from typing import List

# Select an element m from nums.
# Remove the selected element m from the array.
# Add a new element with a value of m + 1 to the array.
# Increase your score by m.


class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        score = 0
        # get the biggest element, add it to score, replace it with +1 to it repeate for k
        n = nums.index(max(nums))
        for turn in range(k):
            m = max(nums)
            print(m)
            score += m
            nums[n] = m + 1
            print(nums)
        return score


nums = [1, 2, 3, 4, 5]
k = 3


print(Solution().maximizeSum(nums, k))
