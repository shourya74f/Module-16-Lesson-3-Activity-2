print("XOR all numbers")
print("List: [2, 3, 4, 3, 2]")
print("Odd occuring: ", 2^3^4^3^2)

n=int(input("Enter a number: "))
nu=[3, n, 5, 3, 5]
g=input("Which number in "+str(nu)+" appears once?")
r=0
for x in nu:
    r^=x
print("XOR cancels")
print("List: ", nu, "Odd occuring: ", r, "Your Guess: ", g)
