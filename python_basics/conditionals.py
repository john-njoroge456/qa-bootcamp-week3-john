# Conditionals - if, elif, else

x = 7
y = 7

# if / else
if x > y:
    print(f'{x} is greater than {y}')
else:
    print(f'{y} is greater than or equal to {x}')

# elif - check more than one condition
if x > y:
    print(f'{x} is greater than {y}')
elif x == y:
    print(f'{x} is equal to {y}')
else:
    print(f'{y} is greater than {x}')

# Nested if
if x > 2:
    if x <= 10:
        print(f'{x} is greater than 2 and less than or equal to 10')

# Logical operators (and, or, not) - combine conditions
if x > 2 and x <= 10:
    print(f'{x} is greater than 2 and less than or equal to 10')

if x > 2 or x <= 10:
    print(f'{x} is greater than 2 or less than or equal to 10')

if not x == y:
    print(f'{x} is not equal to {y}')
else:
    print(f'{x} is equal to {y} (so "not x == y" is False)')
# Membership operators (in, not in) - check if a value is inside a list
numbers = [1, 2, 3, 4, 5]

# in
if x in numbers:
    print(x in numbers)

# not in
if x not in numbers:
    print(x not in numbers)

# Identity operators (is, is not) - check if two names point to the SAME object
# is
if x is y:
    print(x is y)

# is not
if x is not y:
    print(x is not y)