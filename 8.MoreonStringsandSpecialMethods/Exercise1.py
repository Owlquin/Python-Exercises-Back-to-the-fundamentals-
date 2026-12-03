"""
(Occurrences of a specified character) Write a function
that finds the number of
occurrences of a specified character in a string using the
following header:
def count(s, ch):
The str class has the count method. Implement your method
without using the
count method. For example, count("Welcome", 'e') returns 2.
Write a test
program that prompts the user to enter a string followed by

a character and dis-
plays the number of occurrences of the character in the

string.
"""


ssn = input("Enter your social security number: ")

# Check if the SSN contains exactly 11 characters
if len(ssn) == 11:

    # Check if the hyphens are in the correct positions
    if ssn[3] == "-" and ssn[6] == "-":

        # Check if all remaining characters are digits
        if (ssn[0:3].isdigit() and ssn[4:6].isdigit() and
                ssn[7:11].isdigit()):
            print("Valid SSN")
        else:
            print("Invalid SSN")

    else:
        print("Invalid SSN")

else:
    print("Invalid SSN")