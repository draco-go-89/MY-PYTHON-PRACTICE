# Ask user for the number
num = int(input("Multiplication table of: "))

# Ask user for the range limit
# limit = int(input("Stop at " + str(num) + " X "))
limit = int(input("Till: "))  

# Print multiplication table up to that limit
for i in range(1, limit + 1): # start at 1 and stop at the limit
    print(num, "x", i, "=", num * i)
