def duplicate_numbers(nums):
    seen = set()

    for i in nums:
        if i in seen:
            return True
        seen.add(i)
        # seen.count(set)
    return False

nums = [10,10,20,30,30,34,45]


result = duplicate_numbers(nums)

print(result)

