from typing import List # this is used to add type hints for List type

def get_sum(nums: List[int]) -> int:
    sum=0
    for element in nums:
        sum=sum+element
    return sum

def get_min(nums: List[int]) -> int:
    minimun=1000000
    for element in nums:
        if element<minimun:
            minimun=element
    return minimun

def get_max(nums: List[int]) -> int:
    maximun=0
    for element in nums:
        if element>maximun:
            maximun=element
    return maximun

# do not modify below this line
print(get_sum([1, 2, 3, 4, 5]))
print(get_sum([5, 4, 5, 6]))

print(get_min([7, 3, 4, 5]))
print(get_min([5, 4, 5, 6]))

print(get_max([7, 3, 4, 5]))
print(get_max([5, 4, 5, 6]))
