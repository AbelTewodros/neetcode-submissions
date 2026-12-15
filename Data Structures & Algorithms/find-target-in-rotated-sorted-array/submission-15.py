class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start_idx = self.findMin(nums) 
        def Search(left,right):
            while left <= right:
                mid = (right-left)//2 + left
                cur_val = nums[mid]
                if cur_val == target:
                    return mid
                if cur_val < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1
        res = Search(0,start_idx-1)
        if res == -1:
            res = Search(start_idx,len(nums)-1)
        return  res

        
    def findMin(self,nums):
        left, right = 0, len(nums)-1
        mini = 0
        while left <= right:
            mid = (right-left)//2 + left
            if nums[mid] <= nums[right]:
                if nums[mini] > nums[mid]:
                    mini = mid
                right = mid - 1
            else:
                left = mid + 1
        return mini

