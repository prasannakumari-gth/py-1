'''def recursive_sum(lst):
    total = 0
    for item in lst:
        if isinstance(item, list):  # if the element is a list, recurse
            total += recursive_sum(item)
        else:  # if it's a number, add it
            total += item
    return total


x = [1, 2, 3, [1, 2, 3], 4, 5, 6, [3, 4, 5, [2, 3, 4, [1, 2, 3]]]]
print(recursive_sum(x))'''




def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

'''# Print Fibonacci series up to n terms
n_terms = int(input("Enter number of terms: "))

print("Fibonacci series:")
for i in range(n_terms):
    print(fibonacci(i), end=" ")'''


'''# List of phone numbers
numbers = ["9876543210", "9123456780", "9988776655"]

# Use map to add country code
with_code = list(map(lambda num: "+91-" + num, numbers))

print(with_code)'''


'''# List of product prices in USD
prices_usd = [10, 25, 40, 100]

# Conversion rate
usd_to_inr = 83

# Use map to convert
prices_inr = list(map(lambda p: p * usd_to_inr, prices_usd))

print(prices_inr)'''


'''# List of emails
emails = ["prasanna@gmail.com", "abc@yahoo.com", "xyz@gmail.com"]

# Use filter to keep only Gmail IDs
gmail_ids = list(filter(lambda e: e.endswith("@gmail.com"), emails))

print(gmail_ids)'''


# List of product names
products = ["Pen", "Notebook", "Laptop", "Charger", "Bag"]

# Use filter to keep names with length <= 5
short_names = list(filter(lambda name: len(name) <= 5, products))

print(short_names)




