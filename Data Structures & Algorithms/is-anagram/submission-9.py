class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        my_hash_s={}
        my_hash_t={}
        for element in s:
            if element in my_hash_s:
                my_hash_s[element]+=1
            else:
                my_hash_s[element]=1
        
        for element in t:
            if element in my_hash_t:
                my_hash_t[element]+=1
            else:
                my_hash_t[element]=1
        
        return my_hash_t==my_hash_s