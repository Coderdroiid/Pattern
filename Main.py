#taking input from the user - number of rows the pattern wil have
n=int(input("Enter the number of rows for your pattern: "))

#print the title
print(f"A right angled pattern with {n} rows.")

#outer loop - print the number of rows
for i in range(n):
    #inner loop - print the row content(pattern)
    for j in range(i + 1):
        #display the result
        print("*",end="") #At the end of every row there will be a space
    #ensure the next pattern goes to next line
    print()