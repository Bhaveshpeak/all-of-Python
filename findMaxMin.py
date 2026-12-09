def find_max(nums):
    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return largest
def find_min(nums):
    smallest = nums[0]
    for num in nums:
        if num < smallest:
            smallest = num
    return smallest
def sec_Large(nums):
    largest = find_max(nums)
    sec_L = find_min(nums)
    for num in nums:
        if num > sec_L and num != largest:
            sec_L = num
    return sec_L 
def sec_Small(nums):
    smallest = find_min(nums)
    sec_Small = find_max(nums)
    for num in nums:
        if num < sec_Small and num != smallest:
            sec_Small = num
    return sec_Small 
           

numbers = []

for i in range(5):
    num = int(input(f"Enter number {i + 1}: "))
    numbers.append(num)

print("Your list:", numbers)
print("Maximum number:", find_max(numbers))
print("smallest number:", find_min(numbers))
print("Second largest:", sec_Large(numbers))
print("Second smallest:", sec_Small(numbers))