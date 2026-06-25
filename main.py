# List Comprehension
squares_list = [num ** 2 for num in range(1, 11)]

# Set Comprehension
squares_set = {num ** 2 for num in range(1, 11)}

# Dictionary Comprehension
squares_dict = {num: num ** 2 for num in range(1, 11)}

print("List of Squares:")
print(squares_list)

print("\nSet of Unique Squares:")
print(squares_set)

print("\nDictionary of Numbers and Squares:")
print(squares_dict)