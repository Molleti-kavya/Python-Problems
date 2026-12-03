nums = [3, 4, 1, 5, 3, -5]
k = 8
# #Method -1
# temp = []
# n = len(nums)
# k = k%n
# for i in range(k):
#     temp.append(nums[i])
# for i in range(k,n):
#     nums[i-k] = nums[i]
# for i in range(n-k,n):
#     nums[i] = temp[i-(n-k)]
# print(nums)

# Method - 2
def reverse(arr,start,end):
    while start < end :
        arr[start], arr[end] = arr[end],arr[start]
        start += 1
        end -= 1
n = len(nums)
k = k%n
reverse(nums,0,k-1)
reverse(nums,k,n-1)
reverse(nums,0,n-1)
print(nums)