class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # list is in non-decreasing order and ptr1 < ptr2
        # ptr2 walk backward from end and ptr1 walk forward from start of list
        z = target
        L = len(numbers)
        ptr1 = 0 
        ptr2 = L-1 # 0-indexed pointers
        while ptr1 < ptr2: # if they equal or cross, that's a failure
            x, y = numbers[ptr1], numbers[ptr2] # value at pointers
            if x + y == z:
                break
            elif z - x > y: # x is too small, increase it
                ptr1 = ptr1+1 
            elif z - x < y: # y is too large, decrease it
                ptr2 = ptr2-1
        return [ptr1+1, ptr2+1] # 1-indexed pointers
        