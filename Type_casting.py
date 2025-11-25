#1. What is the type of the result when you add an integer 7 to a float 2.3?

num_int=7
num_float=2.3
result =num_int+ num_float
print(result)
print(type(result))

#2.Try this code and predict the output

x = 4
y = 5.0
z = x + y
print(z, type(z))

#1. Convert the string "250" into an integer and subtract 50. What is the result?

num_str="250"
num_int=int(num_str)
print(num_int-50)

#2. What happens if you try int("hello")? Explain.

# In python,int() converts a string to an integer, but but "hello" is not a valid number ,so it gives an error.

#  1. Convert the integer 12 to a float and multiply by 3.5. What is the result?

x=12
y=float(x*3.5)
print(y)

#2. Convert 0 to a float. What is the type and value?

x=0
y=float(x)
print(x,type(x))

#1. Convert 7.89 into an integer. What is the result?

x=7.89
y=int(7.89)
print(y)

#2. If x = 12.0, convert it to int. Does the value change?

x=12.0
y=int(12.0)
print(y)
#yes the value changes from being 12.0 to 12

#1. Convert the integer 100 to a string and concatenate it with " apples".

x=100
msg=" i have  " + str( x)  +  " apples she gave me "
print(msg)
#2. What is the result of:
num = 45
print("Number: " + str(num))

#1. Convert "7.2" to a float and add 2.8. What is the result?

x=7.2
y=float(x + 2.8)
print(y)


#2. Convert "10" to float and multiply by 3. What is the output?

x=10
y=float(x * 3) 
print(y)

#1. What is the boolean value of [] and [0]?

x=[]
y=bool(x)
print(y)

x=[0]
y=bool(x)
print(y)

#2. Predict the result:0
x = ""
y = bool(x)
print(y)

#3. Convert 5 to boolean. What is the result?
x=5
y=bool(x)
print(y)

#1. Ask the user for two numbers as input, convert them to integers, add them,and
#display the result.

num1 = int (input("first_number:"))
num2=int(input("second_number:"))
y=num1 + num2
print (y)

#2.Ask the user for their age as a string input, convert to integer, and print a message.
#You are <age> years old
x= input ("write_your_age:")
y=int(x)
print(f"You are {y} years old.")




#3.Convert a float 12.75 to integer, string, and boolean. Print the value and type foreach conversion.

x=12.75
y=int(x)
print(y,type(y))

x=12.75
y=str(x)
print(y,type(y))


x=12.75
y=bool(x)
print(y,type(z))






