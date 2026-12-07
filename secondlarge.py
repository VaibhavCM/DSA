# def second(numbers):
#     largest = float('-inf')
#     second_large = float('-inf')

#     for number in numbers:
#         if number > largest:
#            second_large = largest
#            largest = number

#         elif number > second_large and number != largest:
#             second_large = number
            
#     return second_large

# numbers = [20,10,10,35,6,9,7,5]
# print(second(numbers))

# other one way for this

numbers = [20, 10, 5, 20, 10, 5, 30]

unique_numbers = list(set(numbers))

unique_numbers.sort()

print(unique_numbers[-2])