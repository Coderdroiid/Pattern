#take input from user - number of rows
rowsize = int(input("Enter the number of rows: "))

if rowsize%2==0:
    halfdiamond=int(rowsize/2) #split the diamond into 2
else:
    halfdiamond=int(rowsize/2)+1

#separation between 2 parts
space=halfdiamond-1

#draw the other part of diamond
for i in range(1,halfdiamond+1):
    for j in range(1,space+1):
        print(end=" ")
    space=space-1
    num=1
    for j in range(2*i-1):
        print(end=str(num))
    #increase the numbers in each row
        num=num+1
    print()
space = 1
#loop lower part of triangle
for i in range(1, halfdiamond):
    for j in range(1,space+1):
        print(end=" ")
    space=space+1
    num=1
    for j in range(1,2*halfdiamond - i):
        print(end=str(num)) #print the result
        num=num+1
    print()
    
