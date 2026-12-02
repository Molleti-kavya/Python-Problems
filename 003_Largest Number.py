class Solution:
    def largestElement(self, nums):
        larger_num = -float("inf")
        for n in nums:
            if n > larger_num:
                larger_num = n
        return larger_num
