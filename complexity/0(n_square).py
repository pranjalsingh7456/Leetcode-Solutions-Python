def duplicate(numbers):

    for i in range(len(numbers)):
        for j in range(len(numbers)):

            if i != j  and  numbers[i] == numbers[j]:
                return True

    return False

numbers = [1,23,44,44,55,33,52]

result = duplicate(numbers)

if result :
    print(" FOund duplicate")

else : 
    print("not found")


#  if indxing bhi chaiye to 
def duplicate(numbers):

    for i in range(len(numbers)):
        for j in range(i + 1 , len(numbers)):

            if numbers[i] == numbers[j]:
                return numbers[i] , i , j

    return None

numbers = [1,23,44,44,55,23,52]

result = duplicate(numbers)

if result is not None :
    value , index1 , index2 = result
    print(" FOund duplicate", value)
    print(" FOund index1 ", index1)
    print(" FOund index2", index2)
else : 
    print("not found")
