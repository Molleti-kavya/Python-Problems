class Solution:
    def secondLargestElement(self, nums):
        larger_num = -float("inf")
        second_larger_num = -float("inf")
        for n in nums:
            if n > larger_num :
                second_larger_num = larger_num
                larger_num = n
            elif larger_num > n > second_larger_num :
                second_larger_num = n
        return -1 if second_larger_num == -float("inf") else second_larger_num