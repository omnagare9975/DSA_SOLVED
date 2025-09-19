def CountZerosAndOne(nums):
    CountZeros = 0
    CountOnes = 0

    for i in range(len(nums)):
        if (nums[i]) == 0:
            CountZeros+=1
        else:
            CountOnes+=1
    
    for k in range(CountZeros):
        nums[k] = 0
    
    for j in range(CountZeros ,len(nums)):
        nums[j] = 1
    return nums

        







if __name__ == '__main__':

    nums = [0, 1 , 0 , 1 , 0, 0]
    
    print(CountZerosAndOne(nums))

# s = 0
# e = len(nums) - 1


# while s <e:
#     if nums[s] == 0:
#         s+=1
#     elif nums[e] == 1:
#         e-=1
#     else:
#         nums[s] , nums[e] = nums[e] , nums[s]
#         s+=1
#         e-=1


# print(nums)



