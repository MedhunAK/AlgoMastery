def Two_sum(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                return [i,j]
    return [-1, -1]

nums=[2, 7, 11, 15]
target= 9

result=Two_sum(nums,target)
print("Result: ",result)
