class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def bin_search(arr,val):
            l,r = 0,len(arr)-1
            while l <= r:
                m = (r-l)//2 + l
                if arr[m] == val:
                    return True
                elif arr[m] > val:
                    r = m-1
                else:
                    l = m+1
            return False
        for i in range(len(matrix)):
            if matrix[i][-1] >= target:
                return bin_search(matrix[i],target)

        return False