class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        my_list=[]
        my_hash={}
        for element in strs:
            #tuple(sorted(element)) is the key, the sorted value, and value is the correct one
            if tuple(sorted(element)) in my_hash:
                my_hash[tuple(sorted(element))].append(element)
            else:
                my_hash[tuple(sorted(element))]=[element]
        
        for element in my_hash:
            my_list.append(my_hash[element])

        return my_list




#strs = ["act","cat","hat"]
#convert the values in list once the hash is Done