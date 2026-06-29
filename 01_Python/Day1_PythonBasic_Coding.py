# Python is a high-level, interpreted programming language known for its simplicity and readability. 
# It supports multiple programming paradigms, including procedural, object-oriented, and functional programming. 
# Python is widely used in various fields such as web development, data analysis, artificial intelligence, scientific computing, and more.

# Indentation in Python is crucial as it defines the structure and flow of the code. 
# Unlike many other programming languages that use braces or keywords to define blocks of code,
# Python uses indentation (whitespace) to indicate the beginning and end of code blocks. 
# This makes the code more readable and enforces a consistent coding style.

# # is used to add comments in Python. 
# Comments are ignored by the interpreter and are meant for developers to explain the code, making it easier to understand.

# """ is used to create multi-line comments or docstrings in Python.

# Python variables are used to store data values.

x=10  # Assigning an integer value to variable x
y=5.5  # Assigning a float value to variable y  
z= "Hello, World!"  # Assigning a string value to variable z

print(x)  # Printing the value of variable x

print(type(x))  # Printing the data type of variable x

a = b = c = 1  # Assigning the same value to multiple variables
print(a, b, c)  # Printing the values of variables a, b, and c

d = "Learning Python"  # Assigning a string value to variable d
print(z, d)  # Printing the values of variables z and d

"""
Python data types are used to define the type of data that a variable can hold.
Data types in Python include:
1. Numeric Types: int, float, complex 
2. Sequence Types: list, tuple, range
3. Text Type: str
4. Set Types: set, frozenset
5. Mapping Type: dict
6. Boolean Type: bool
7. Binary Types: bytes, bytearray, memoryview
"""

"""
Python numeric types include integers, floating-point numbers, and complex numbers.
Integers (int) are whole numbers without a decimal point. x = 10 is an example of an integer variable.
Floating-point numbers (float) are numbers with a decimal point.  y = 5.5 is an example of a floating-point variable.
Complex numbers (complex) consist of a real part and an imaginary part. z = 3 + 4j is an example of a complex number variable.
Conversion between numeric types can be done using built-in functions like int(), float(), and complex().
"""
x = float(x)  # Converting integer x to float
print(x)  # Printing the converted float value of x

# Strings in Python are sequences of characters enclosed in single quotes, double quotes, or triple quotes.
# in can be used to check if a substring exists within a string.
# Use the len() function to get the length of a string.

# Slices can be used to extract a portion of a string. The syntax for slicing is string[start:end], where start is the index of the first character to include, and end is the index of the first character to exclude.

str = "Hello, World!"
str1 = str[0:5]  # Extracting the substring "Hello" from str
print(str1)  # Printing the extracted substring 
str2 = str[7:]  # Extracting the substring "World!" from str
print(str2)  # Printing the extracted substring 
str3 = str[-6:-1]  # Extracting the substring "World" from str using negative indexing
print(str3)  # Printing the extracted substring
str4 = str[:3]  # Extracting the substring "Hel" from str
print(str4)  # Printing the extracted substring

"""
upper() -  convert characters in a string to uppercase.
lower() -  convert characters in a string to lowercase.
strip() -  remove leading and trailing whitespace from a string.
split() -  split a string into a list of substrings based on a specified delimiter.
replace() -  replace occurrences of a specified substring with another substring."""

# f-strings (formatted string literals) are a way to embed expressions inside string literals, using curly braces {}.
name = "Alice"      
age = 30
greeting = f"Hello, my name is {name} and I am {age} years old."  # Using f-string to create a formatted string
print(greeting)  # Printing the formatted string

# escaping characters in strings is done using the backslash \ character.
# For example, to include a single quote inside a string enclosed in single quotes,
#  you can use the backslash to escape it: 'It\'s a beautiful day!'    

# Boolean values in Python are represented by the keywords True and False.
# They are often used in conditional statements and logical operations.
# 0 is considered False, while any non-zero value is considered True.
# empty values, such as (), [], {}, "", the number 0, and the value None. And of course the value False evaluates to False.

"""
Python Operators are special symbols that perform operations on variables and values.
Python supports various types of operators, including:
1. Arithmetic Operators: +, -, *, /, %, **, //
2. Comparison Operators: ==, !=, >, <, >=, <=
3. Assignment Operators: =, +=, -=, *=, /=, %=, **=, //=
4. Logical Operators: and, or, not
5. Bitwise Operators: &, |, ^, ~, <<, >>

Python has two division operators:

/ - Division (returns a float)
// - Floor division (returns an integer)

Assignment operators are used to assign values to variables.
For example, x += 5 is equivalent to x = x + 5, which adds 5 to the current value of x and assigns the result back to x.

Walrus operator (:=) is used to assign a value to a variable as part of an expression.
For example, if (n := len(my_list)) > 10: assigns the length of my_list to the variable n and checks if it is greater than 10 in a single line.

Comparison operators are used to compare two values and return a boolean result (True or False).
For example, x == y checks if the value of x is equal to the value of y and returns True if they are equal, otherwise it returns False.    

Logical operators are used to combine conditional statements and return a boolean result.
For example, x > 5 and y < 10 checks if both conditions are true and returns True if they are, otherwise it returns False.

Identity operators are used to compare the memory locations of two objects.
is - Returns True if both variables point to the same object in memory.
is not - Returns True if both variables point to different objects in memory.
For example, x is y checks if x and y refer to the same object in memory and returns True if they do, otherwise it returns False.


Difference Between is and ==
is - Checks if both variables point to the same object in memory
== - Checks if the values of both variables are equal
"""

x = [1, 2, 3]
y = [1, 2, 3]

print(x == y) # Checks if the values of x and y are equal, which is True since both lists contain the same elements.
print(x is y) # Checks if x and y refer to the same object in memory, which is False since they are two separate list objects with the same values.

"""
Membership operators are used to test if a value is present in a sequence (like a list, tuple, or string).
in - Returns True if a value is found in the specified sequence.
not in - Returns True if a value is not found in the specified sequence.
For example, 'a' in 'apple' checks if the character 'a' is present in the string 'apple' and returns True, while 'b' not in 'apple' checks if the character 'b' is not present in the string 'apple' and returns True.
"""