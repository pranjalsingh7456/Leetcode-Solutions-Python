#  Two Pointer Techinique

def twopointer(Number , Target):
    left = 0 
    right = len(Number) - 1 

    while left < right:
        total = Number[left] + Number[right]

        if total == Target:
            return (Number[left], Number[right] )
        elif Target > total:
            left = left - 1 
        else:
            right = right - 1
    return []

Number = [1,3,4,5,7,9,10]

print(twopointer(Number , 20))