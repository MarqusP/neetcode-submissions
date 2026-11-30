class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        min_num = 0 

        while l <= r:
            # calculate the mid 
            mid = (l + r) // 2
            print(nums[mid])
            if l == 0 and r == len(nums) - 1:
                min_num = nums[mid]
            else:
                min_num = min(min_num, nums[mid])
                
            if nums[l] > nums[r]:
                l += 1
            else: 
                r -= 1

        return min_num