def searchRange(nums , target):
        FirstOccurence = -1
        LastOccurence = -1
        
        arr = []
        s = 0
        e = len(nums) -1

        while s <= e:
            mid = s + (e - s) // 2

            if nums[mid] == target:
                FirstOccurence = mid
                e = mid - 1
            elif nums[mid] < target:
                s = mid + 1
            else:
                e = mid - 1   

        start = 0
        end = len(nums) - 1

        while start <=  end:
            mid = start + (end - start) // 2

            if nums[mid] == target:
                LastOccurence = mid
                start = mid + 1
            elif nums[mid] < target:
                start = mid + 1
            else:
                end = mid - 1   
        
        arr.append(FirstOccurence)
        arr.append(LastOccurence)

        return arr
    
    
if __name__ == '__main__':
    arr = [5,7,7,8,8,10]
    print(searchRange(arr ,7 ))


