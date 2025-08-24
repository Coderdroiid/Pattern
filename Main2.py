#create a floyd`s triangle - a right anled triangle with numbers
#ask the user for number of rows
rows = int(input("Enter the number of rows:"))

#initialize the number
number = 1

#title
print(f"A Floyd`s triangle with {rows} rows")

#outer loop - number of rows
for i in range(1,rows+1):
    #inner loop - print the numbers
    for j in range(1,i+1):
        print(number,end="")
        #each row has the number increasing
        number = number + 1
    #print each number on their own rows
    print()