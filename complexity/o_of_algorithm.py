def find_name(name, target):
    left =0 
    right = len(name) - 1 

    while left <= right:
        middle = (left + right ) // 2 

        if name[middle] == target:
            return middle
        
        elif name[middle] < target:
            left = middle + 1 

        else :
            right = middle - 1 
    return -1 

name = [1,23,45,67,77,88,99]

target = 45 

result = find_name(name,target )

if result != -1 :
    print("target is found" , result)
else :
    "not found"


# def find_name(names, target):
#     left = 0
#     right = len(names) - 1

#     while left <= right:
#         middle = (left + right) // 2

#         if names[middle] == target:
#             return middle

#         elif names[middle] < target:
#             left = middle + 1

#         else:
#             right = middle - 1

#     return -1

# names = [1,23,45,67,77,88,99]

# target = 45 

# result = find_name(names,target )

# if result != -1 :
#     print("target is found" , result)
# else :
#     "not found"