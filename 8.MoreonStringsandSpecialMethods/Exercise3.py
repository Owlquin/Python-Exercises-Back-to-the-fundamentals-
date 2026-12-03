"""
Longest common prefix) Write a method that returns the
longest common prefix
of two strings. For example, the longest common prefix of
distance and
disinfection is dis. The header of the method is:
def prefix(s1, s2)
If the two strings have no common prefix, the method
returns an empty string.
Write a main method that prompts the user to enter two
strings and displays their
common prefix.
"""

def prefix(s1,s2):
    index = 0
    #stores the matching characters
    common = ""
    #compares characters while both strings have characters remaining
    while index < len(s1) and index < len(s2):
        if s1[index] == s2[index]:
            #add matching character to prefix
            common+= s1[index]
            #moves on to next character
            index +=1
        else:
            break
    return common

def main():
    str1 = input("Enter the first string: ")
    str2 = input("Enter the second string: ")
    common_prefix = prefix(str1,str2)
    print("The common prefix is : ", common_prefix)

main()