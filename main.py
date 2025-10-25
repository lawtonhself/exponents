# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 15: Get an int value of base raises to the power of exponent
#
# Write a function called exponent(base, exp) that returns an
# int value of base raises to the power of exp.

def exponent(base, exp):
    """
    uses the exponent operator '**' to take the base and raise it by the exp
    """
    x = base ** exp
    print(f"{base} raised to the power of {exp} is {x}")


# calls the function with 2 examples
exponent(2, 5)
exponent(5, 4)
