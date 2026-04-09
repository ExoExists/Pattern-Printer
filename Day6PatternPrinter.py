#Right Triangle
def rightTriangle():
    for i in range(1,6):
        print("*" *i)


#Centered Triangle
def centeredTriangle():
    rows=4
    for i in range(rows):
        print(" " * (rows-i-1) + "*" * (2*i+1))

#Inverted Triangle
def invertedTriangle():
    rows=4
    for i in range(rows):
        print(' '*(i) + "*" * (7-i*2))


#Square
def square():
    size=5
    for i in range(size):
        print("*"*size)

print("Right Triangle")
rightTriangle()
print("Centered Triangle")
centeredTriangle()
print("Inverted Triangle")
invertedTriangle()
print("Square")
square()