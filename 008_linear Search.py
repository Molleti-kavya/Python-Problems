nums =[2, -4, 4, 0, 10]
target = 6
n = len(nums)
for i in range(n):
    if nums[i]==target:
        print(i)
        break
else:
    print(-1)