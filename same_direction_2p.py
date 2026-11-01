def same_dir(names):
    left = 0 
    for right in range(1 , len(names)):
        if names[right] != names[left]:
                    left = left +1
                    names[left] = names[right]
        
        
    return left+1

names = ["Alok" , "Alok", "Pranjal", "Daksh" , "kunti"]
count = same_dir(names)
print(names[:count])

