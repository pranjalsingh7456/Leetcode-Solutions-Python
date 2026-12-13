# class Solution(object):
def twoSum( numbers, target):

       
        left = 0
        right = len(numbers) - 1
        

        while(left < right):

            sum = numbers[left] + numbers[right]

            if target == sum:
                return [left +1 , right + 1]
            
            elif target > sum:
                left += 1
            else:
                right -= 1

        return [left +1,right + 1]


numbers = [1,2,3,4,5,67,8,8,10]
target = 15

alok = twoSum(numbers,target)

print(alok)