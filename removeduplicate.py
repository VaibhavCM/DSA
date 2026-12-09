def duplicate(numbers):
    slow = 0
    for fast in range(len(numbers)):
        if numbers[fast] != numbers[slow]:
            slow += 1
            numbers[slow] = numbers[fast]

    return numbers[:slow+1]
numbers = [1,1,2,2,3,3,3]
print(duplicate(numbers))

