from typing import List

def read_integers() -> List[int]:
    my_list=[]
    variable=input()
    newList=variable.split(",")
    for element in newList:
        my_list.append(int(element))
    
    return my_list

    
# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
