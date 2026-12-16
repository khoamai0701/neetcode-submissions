class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        
        while l <= r:
            middleInd = (r + l) // 2
            if target > nums[middleInd]:
                l = middleInd  + 1
            elif target < nums[middleInd]:
                r = middleInd - 1
            else:
                return middleInd
        return -1
