class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_hash={}
        for element in nums:
            if element in my_hash:
                my_hash[element]+=1
            else:
                my_hash[element]=1
        
        for element in my_hash:
            if my_hash[element] > 1:
                return True
        
        return False
         