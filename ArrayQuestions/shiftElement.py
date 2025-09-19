def rotateRight(nums, k):
    n = len(nums)
    k = k % n  # Handle cases where k > n
      
    return nums[-k:] + nums[:-k]


# Example Usage
nums = [10, 20, 30, 40, 50]
k = 2
print(rotateRight(nums, k))  # Output: [40, 50, 10, 20, 30]
