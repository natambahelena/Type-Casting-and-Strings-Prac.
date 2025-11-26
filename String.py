#1. Print the first and last character of "Programming".

word="programming"
print(word [0])
print(word[10])

#2. Extract the substring "gram" from "Programming" using slicing.

word="Programming"
print(word[3:7])

#3. Reverse the string "Python" using slicing.

word="Python"
y=word[::-1 ]
print(y)

#1. Concatenate "Python" and "Rocks" with a space in between.

first="Python"
second="Rocks"
msg=first + " " + second
print(msg)
#2. Combine "Data" and "Science" into a single string.

first="Data"
second="Science"
msg=first+""+second
print(msg)

#1. Print your name and age using f-strings.

name="hellena"
age=24
print(f"My name is {name} and I am {age} years old")

#2. Use format() to print "I love Python" with a variable storing "Python"

word= "Python"
print("I love {}.". format(word))
#3. Use % formatting to display "Score: 95%" with a variable score = 95.

score=95
print(f"score: {score}%")


#. Convert "python" to "PYTHON".

text="python" 
print(text. upper())


# Remove extra spaces from " Data Science "
  
text="Data Science"
msg= "Data" +""+"Science"
print(msg)

# Replace "Java" with "Python" in "I love Java".

text= "I love Python"
print(text.replace("Python","Java") )

# Split "apple,banana,cherry" into a list.

text="apple,banana,cherry"
msg=text.strip().split()
print(msg)

 #Join ["Python", "is", "fun"] with spaces to form a sentence.

text="Python", "is", "fun"
msg="Python" + " "+ "is"+ " "+"fun"
print(msg)

# Print "Hello" and "Python" on two separate lines.

text="Hello Python"
print("Hello" "\n" "Python") 


# #Print a path "C:\newfolder\test" correctly using escape characters.

path="C:\newfolder\test" 
print("Tab\tSpace")

#1. Change "Python" to "Pyxhon" by creating a new string.
s="Python"
new_s="x" + s[3:]
print(new_s)

#2. Try changing a character directly and note the error.
my_string="Python"
my_string[0]="P"
print(my_string)
#runnimg this will give a TypeError





