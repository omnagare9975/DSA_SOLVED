def longestSubarrayWithSumK(nums, k):
    n = len(nums)
    max_len = 0

    for i in range(n):
        curr_sum = 0
        for j in range(i, n):
            curr_sum += nums[j]
            if curr_sum == k:
                max_len = max(max_len, j - i + 1)

    return max_len




if __name__ == '__main__':
    nums = [-1 , 1 , 1]
    print(longestSubarrayWithSumK(nums , 5))