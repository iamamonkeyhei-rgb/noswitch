#threeno

a = int(input("Enter a number: (A) ")) 
b = int(input("Enter another number: (B) ")) 
c = int(input("Enter another number: (C) ")) 

temp = c
c = b
b = a
a = temp

print ("\n A's value will be put in B \n B's value will be put in C \n C's value will be put in A\n")

print("A went from", b, "to", a )
print("B went from", c, "to", b)
print("C went from", a, "to", c)
