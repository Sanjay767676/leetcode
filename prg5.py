nums = list(map(int, input("Enter numbers separated by commas: ").split(',')))
val = int(input("Enter the value to remove: "))

while val in nums:
    nums.remove(val)

print(len(nums))
print(nums)

#You are building a shopping cart module in an e-commerce app. The cart items are stored in an array nums. When a user removes a product, the backend must r
#emove all occurrences of that product ID val in-place and return the new length of the cart. The updated list is then shown in the UI. 