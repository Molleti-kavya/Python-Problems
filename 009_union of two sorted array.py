# Input: nums1 = [1, 2, 3, 4, 5], nums2 = [1, 2, 7]
# Output: [1, 2, 3, 4, 5, 7]
# # Method -1 : TC --> O(N+M LOG(N+M))
# nums1 = [1, 2, 3, 4, 5]
# nums2 = [1, 2, 7]
# unique = set()
# for ele in nums1:
#     unique.add(ele)
# for ele in nums2:
#     unique.add(ele)
# print(sorted(list(unique)))

# Method - 2: TC -->O(n+m)
nums1 = [3, 4, 6, 7, 9, 9]
nums2 = [1, 5, 7, 8, 8]
result =[]
i,j = 0,0
n,m = len(nums1) , len(nums2)
while i<n and j<m:
    if nums1[i]<= nums2[j]:
        if not result or result[-1]!=nums1[i]:
            result.append(nums1[i])
        i += 1
    else:
        if not result or result[-1]!=nums2[j]:
            result.append(nums2[j])
        j += 1
while i<n:
    if not result or result[-1] != nums1[i]:
        result.append(nums1[i])
    i += 1
while j<m:
    if not result or result[-1] != nums2[j]:
        result.append(nums2[j])
    j += 1
print(result)