# wscubetech
# Inverted Right-Angled Triangle in Python

rows = int(input("enter the row size "))
for i in range(rows,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()


# Output
# enter the row size 4
# * * * * 
# * * * 
# * * 
# * 

---------------------------------------------------------------------------------------------------------
for i in range(5,0,-1):
    for j in range(1,i+1):
        print("& ",end="")
    print()

Output:
& & & & & 
& & & & 
& & & 
& & 
& 
---------------------------------------------------------------------------------------------------------
