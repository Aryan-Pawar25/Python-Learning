# Defining variables for labours
first_labour_name= "Mahesh"
second_labour_name = "Mithilesh"
third_labour_name = "Ramesh"
fourth_labour_name = "Sumesh"

# Defining labour Wages
first_labour_wage = 500
Second_labour_wage = 600
third_labour_wage = 700
fourth_labour_wage = 800

#printing using String formatting
print("Labour Name: {} , Daily Wage: {}".format(first_labour_name, first_labour_wage))
print("Labour Name: {} , Daily Wage: {}".format(second_labour_name, Second_labour_wage))
print("Labour Name: {} , Daily Wage: {}".format(third_labour_name, third_labour_wage))
print("Labour Name: {} , Daily Wage: {}".format(fourth_labour_name, fourth_labour_wage))


import inspect

# Get the line number where the paragraph starts
line_number = inspect.currentframe().f_lineno + 2

print("Paragraph is printing from line number:", line_number)

print("\"\"\" Programming aasan hai. We are going to learn this in depth. While learning we have to make sure that")
print("we are implemeting all the logics by ourself. The aim here is to build our \"4 BHK\" house with the")
print("help of 'Python programming'. We have total land is of \\100 ft * 100ft /, to colmplete the house")
print("we have total 6 labours with 'different skill set like \"\\\\ building wall or building roof \\\\\".")
print("        I have to print this paragraph as it is given here.\"\"\"")


# Another Question answer
"""Q4. When do we get NameError?

In Python, a NameError occurs when the program tries to use a variable, function, or name that has not been defined before it is used. Python cannot recognize that name, so it raises an error.

This usually happens in three situations:

1. Using a variable before defining it

If a variable is used without assigning a value to it first, Python does not know what it refers to.

Example:

print(name)

Output:

NameError: name 'name' is not defined
2. Spelling mistake in variable name

Sometimes the variable is defined but used with a different spelling.

Example:

age = 21
print(ag)

Python will give a NameError because ag does not exist.

3. Using a variable outside its scope

If a variable is defined inside a function but used outside, it may cause a NameError.

Example:

def show():
    x = 10

print(x)

Therefore, a NameError happens when Python cannot find the name of a variable or function in the program.

Q5. Python is a high level language. What does that mean by high level?

A high-level programming language is a language that is easy for humans to read, write, and understand. It uses simple English-like syntax and hides the complex details of the computer’s hardware.

In low-level languages, programmers must manage memory, registers, and hardware instructions. But high-level languages allow programmers to focus on logic and problem solving instead of hardware details.

Python is considered a high-level language because:

It has simple and readable syntax

It requires less code compared to many other languages

It automatically handles memory management

It provides many built-in libraries and functions

Example in Python:

print("Hello World")

This single line prints output, while in low-level languages many instructions are required.

Therefore, a high-level language makes programming easier, faster, and more efficient for developers.

Q6. What is Compiled and Interpreted language? List a few.

Programming languages are generally classified based on how their code is executed.

Compiled Language

A compiled language is a language where the entire program is first converted into machine code by a compiler before execution.

Steps:

Write source code.

Compiler converts it into machine code.

Computer executes the compiled program.

Advantages:

Faster execution

Efficient performance

Examples of compiled languages:

C

C++

Go

Rust

Example:
In C language the program must be compiled first using a compiler before it runs.

Interpreted Language

An interpreted language executes code line by line using an interpreter instead of compiling the entire program beforehand.

Steps:

Write source code.

Interpreter reads and executes each line directly.

Advantages:

Easier debugging

Faster development

Examples of interpreted languages:

Python

JavaScript

Ruby

PHP

Python is mainly an interpreted language, although internally it first converts code to bytecode and then executes it.

Q7. Get all variables address from RAM and find if something is similar.

In Python, every variable stored in a program occupies some space in RAM (Random Access Memory). Each variable has a unique memory address where its value is stored.

Python provides a built-in function called id() that returns the memory address of a variable.

Example:

a = 10
b = 10
c = 20

print(id(a))
print(id(b))
print(id(c))
Explanation

When the same value is assigned to different variables, Python may store them in the same memory location to optimize memory usage. This concept is known as memory optimization or object reuse.

In the example above:

a and b both store the value 10

Python may assign them the same memory address

c has a different value, so it gets a different memory address

Therefore, when we compare the addresses using id(), we may find that some variables share the same memory address if their values are identical.

This shows that Python manages memory efficiently by reusing objects with the same value instead of creating multiple copies."""

