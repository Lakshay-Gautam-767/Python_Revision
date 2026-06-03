"""
What is Programming?
Programming means instructions which we give to our machine so that we can perform a task.
Print "Hello World" means to display the text "Hello World" on the screen.

1) Low Level/Machine Level Language: human cannot understand it easily, but machine can understand
it easily

2) High Level Programming Language: It is a kind of programming language which is made for human, 
so that human can understand it easily. development is easy in high level language.

Example:
C: It is both high level and low level
C++, Java, Python, etc are High Level language

High Level Language are of two types: 
1) Interpreted Language: An interpreted language is executed line-by-line. The interpreter translates each
line of high-level code into machine code and runs it immediately, without creating a separate compiled file.
2) Compiler Based Language:A compiler-based language is first completely translated into machine code, 
creating an executable file. This compiled file is then run separately.


Python programming language
-- intrepreted based programming language. 
-- development is easy
-- beginner friendly
-- syntax is easy 
Python is used in Data Science, Data Engineering, Data Analyst, Web Development(django, flask, bottle), 
Software Development(tkinter), Automation and Testing(Selenium, pyautogui), Hacking, etc
-- Open Source Programming Language
"""

print("Hello World", end = "%") # By Default end = '\n', that's why print starts in new line
print("Good Evening")
print("Lakshay Gautam")

# Interactive Question (What should be the output of this)
print("good", end = '-')
print("goyal")
print("evening")

"""
Output will be
good-goyal
evening
"""

# Seperator means the character between two words
print("hey", "good evening", sep = '-') # seperator(sep) by default value is, sep = ' ' 

# int x = 10;     In C we have to declare variable
x = 10          # In python we do not have to declare variable

# Now what is the the type of x, is it integer, float, char? Let's check
print(type(x))

x = "10"
print(type(x)) # Now it is string
# Python is dynamically typed programming language, means we do not have to declare variable 
# type, it automatically detects variable type.

# In python there is no difference between string and char, char does not exist in python

x = "abc"
y = 'abc'
z = 'a'
print(type(x), type(y), type(z))   # Even z, single character is consider as string in python


x = "abc"
print("hello", x)
# ====================================================
# Variable is a container which is used to store values in it, so that we can use it in our 
# program later
x = "abc"          # x is variable, "abc" is value
print("hello", x)  # we are using it later

# Comments: Comment does not execute, it is just like a rough note for a programmer.
#           In python there are two types of comments
# 1) Single Line Comment:    # This is single line comment
# 2) Multi Line Comment(docstring):  """It is not
#                                    a multi line comment, It is a docstring,
#                                    but we use it like a multi line comment"""




# It is error we cannot write string in multiple lines using single quote or single 
# double quote, we have to write it in docsttring
# address = "plot no 54, basant bahar
# gopalpura tonk
# 303018"   # Error


# This is Multi Line string
address = """plot no 54, basant bahar
gopalpura tonk
303018"""

# or we can also write it like this both are correct
address = '''plot no 54, basant bahar
gopalpura tonk
303018'''


# String Format
company = "regex software"
print("my company is", company, "located at jaipur")  # Very time and energy consuming 
print(f"my company is {company} located at jaipur")  # string format method

"""We have learned in this class 👇
# What is programming language
# type of programming language
# features of python
# python ka syntax as compared to c language
# syntax formatting
# comments"""

# Homework: 
# 1) read about Python Operators: There are 7 types of Operators, learn all. But 
# we will discuss about these operators(arithmetic, comparision, assigment) tommorrow
# 2) Python 2 vs Python 3 (Read about the difference)


# Final Note: Aaj ki sari cheeze revise krni hai aur kal ke liye yeh H.W. pdh ke ana hai.