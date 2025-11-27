#break & continue 
for i in range(12):
    if(i==10):
        break
    print("5 X ", i+1 , "= ", 5 * (i+1))


for i in range(12):
    if(i==10):
        continue
    print("5 X ", i+1 , "= ", 5 * (i+1))

while True:
    print(i)
    i = i+1
    if(i%100 == 0):
        break
# Some problem solve
#Write a program to input 2 numbers & print their sum

num_1 = int(input("Enter The First NUmber: "))
num_2 = int(input("Enter The Second Number: "))

print("Sum = ", num_1 + num_2)

#wap to input side of a square & print its area

n = int(input("Enter the value: "))
print("Area of a square =",n*n)

#wap to input 2 floating point numbers & print their average 

n1 = float(input("Enter first Number: "))
n2 = float(input("Enter second Number: "))
n3 = (n1+n2)/2
print("Average = ", n3)