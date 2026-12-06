def add_two_numbers() -> int:
    #numbers=input()
    #splitNumbers=numbers.split(",")
    #numberList=[]
    #for element in splitNumbers:
    #    numberList.append(int(element))
    #return sum(numberList)

    numbers=input()
    newList=numbers.split(",")
    num1=int(newList[0])
    num2=int(newList[1])

    return num1+num2
    

# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
