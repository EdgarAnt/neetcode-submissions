def add_two_numbers() -> int:
    numbers=input()
    splitNumbers=numbers.split(",")
    numberList=[]
    for element in splitNumbers:
        numberList.append(int(element))
    return sum(numberList)


# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
