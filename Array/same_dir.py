def same_dir(numbers):
  left  = 0 
  k = 0 
  for right in range (1 , len(numbers)):
    if numbers[left] != numbers[right]:
      left  = left + 1
      numbers[left]  = numbers[right]
    
  return left +1

  

numbers = [1,1,2,2,3,3,3,3,3,4,6,5,5,7]

result = same_dir(numbers)

print(numbers[:result])


# sort honi chaiye array 