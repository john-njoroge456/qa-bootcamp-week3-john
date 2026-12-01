# create a function
def full_name(first_name, last_name):
    print(f"Hello {first_name} {last_name}")
    print("Welcome Aboard")


full_name("John", "Njoroge")

# return values


def getSum(num1, num2):
    total = num1 + num2
    return total

# lambda functions
addNumbers=lambda num1,num2:num1+num2


print(getSum(1, 2))
print(addNumbers(5,4))
