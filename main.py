#Different Data types in Python:
a=5
print("type of a:", type(a))

b=2.5
print("type of b:", type(b))

c= "coding"
print("type of c:", type(c))

d= True
print("type of d:", type(d))



#Typecasting
#Activity 2

#Assigning Different Variables
name = "Penguin"
age = 15
is_student = True
weight = 65.5

#Printing Different Variables and their Data types

print("Name: ", name)
print("Data Type of Name is", type(name))

print("Age: ", age)
print("Data type of age is ", type(age))

print("Weight: ", weight)
print("Data type of weight is ", type(weight))

print("Is_student: ", is_student)
print("Data type of Is_student is ", type(is_student))

# Type casting to convert the datatype of variables

print("\n After Type Casting....")
age = str(age)
print(age)
print("Data Type of age is", type(age))
weight = int(weight)
print(weight)
print("Data Type of Weight is", type(weight))

#String Operation
#Activity 3

#to take string as an input
text = str(input("Enter a string: "))

# Reverse String 
# using step value as -1 to iterate in reverse
revText = text[::-1] 
text = revText

print("Reverse of Given String is:")
print(text)