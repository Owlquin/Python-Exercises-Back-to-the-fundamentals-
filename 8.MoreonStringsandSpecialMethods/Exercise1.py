"""
(Check SSN) Write a program that prompts the user to enter
a Social Security
number in the format ddd-dd-dddd, where d is a digit. The
program displays
Valid SSN for a correct Social Security number or Invalid
SSN otherwise.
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