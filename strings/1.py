name = input("Enter your name: ") # name = "Dhrubo"
print(name[0]) # character at index 0
print(name[1]) # character at index 1
print(name[2]) # character at index 2
print(name[-1]) # character at index -1
print(name[-2]) # character at index -2


# print(name.upper())
# print(name.lower())
print("Upper Case:", name.upper())
print("Lower Case:", name.lower())


print(name.strip())  # Remove unnecessary spaces, when user put spaces before name.LS

print("Total characters:", len(name)) # length of the string