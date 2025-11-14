x=7.77
y="rahul"
print (x) 
print (y)
print(type(x))
print(type(y))
x="Python"
y="is"
z="good" 
print(x,y,z)
print(x+y+z)
print(type(x))
print(type(y))


x = "good"

def my_function():
    print('python is ' + x)

my_function()





#data types

x=5 
print(type(x))

x='name'
print(type(x))

x='5.6'
print(type(x))

x=5.6
print(type(x))

x= 1j
print(type(x))

x= {'apple , banana'}
print(type(x))



x=7
y=3
print(x/y)

#list

my_list = ['gweuf','fh','uhw', 'sdg', 'sdr' , 'wrgrfv']
print(my_list[-4:-1])  

my_list=[1,2,4,5,6]
my_list.insert(2,3)
my_list.append(7)
print(my_list)


#remove

my_list1=[1,2,3,"apple",4,5,6]
my_list1.remove("apple")
print(my_list1)

#sort
list=[2,5,1,4,8]
list.sort()
print(list)

list=[2,5,1,4,8]

list.sort(reverse=True)
print(list)

#strings method
text= "hello python"
print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace("python","world"))
print(text.split())
#format string


x=10
y="rahul"
print(f"my name is {y} and my age is {x}")

#assignment operator
#=  assign
#+=  add and assign
#-=  sub and assign
#*=  mul and assign
#/=  divide and assign
#%=   modulus and assign
#**= exponent and assign
#//=  floor divide and assign

x=5
x+=3
print(x)

#comparison operator
# ==   5==5 true
#  !=  not equal  5!=3 true
#  > greater than 5>3  true
#  < less than   5<3 flase
#   >= greater or equal 5>=5 true
# <= less or equal  5<=3  false

x=10
y=5
print(x==y)
print(x!=y)
print(x>=y)
print(x<=y)
print(x>y)
print(x<y)


#logical operators
# and true if both
# or  true if any
# not reverse value  not true --> false

#identify operators
#check if two variable point to the same object in memory
# is   same object    x=y true 
# is not not same  x is not y true  

x=8
y=x
print(y)
print(x is not y)



#python Tuples
#tuple is an ordered collection of items, similar to list but immutable

#tuples are defined using parenthesis()

#python sets 
# a set is an unordered collection of unique item
# do not allow duplicates
# sets are defined using curly brasis {}

colours={"red","blue","green"}
print(colours)
colours.add("yellow")
print(colours)
colours.remove("red")
print(colours)
#iteration through sets
colours={"red","green","blue"}
for x in colours:
    print(x) 

    #python dicttionary

students={
    "name":"rahul",
    "age":18,
    "grades": "A", 
}
print(students)

#if else in python

  #these are conditional statements that helps in decision making


age=int(input("enter your age:")) 
if age>=18:
     print("you can vote")
else:
     print("you cannot vote")
   


   #elif
age=int(input("enter your age:")) 
if age>18:
    print("you are adult")
elif age<18:
      print("you are minor")
else :
    print("you are teen")

    #mested if
x=int(input("enter your age:")) 


if x > 20:
    print("x is greater than 20")
elif x > 10:
    print("x is greater than 10 but not greater than 20")
else:
    print("x is not greater than 10")
         
        
        #odd even

x=int(input("enter a number:"))
 
if x%2==0:
    print("the number is even")

else:
      print("the number is odd")

      #for loops in python
#a for loop in pythin use to iterate(repeat) over a sequence such as list strings tuples or ranges
#example iteration over a list
fruits={"apple","banana","cherry"}
for fruit in fruits:
     print(fruits)

#iteration in strings

word="python"

for letter in word:
     print(letter)
     

#range
i={1,10,2}
for i in range(1,10,2):
    print(i)

    #nested for loops
for i in range(1,4):
  for j in range(1,3):
      print(f"i={i},j={j}")
#print all number from 1 to 10 using for loops 
for i in range(1, 11):
    print(i)

    #print all even number less than 30 using range
    for i in range(2, 30, 2):
        print(i)
    #iterate over a list of your fav colour and print each one
favorite_colors = ["blue", "green", "purple", "orange", "teal"]

for color in favorite_colors:
    print(color)

    #use a nested for loops to print 3*3 multiplication table
    for i in range(1, 4):
       for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")

    
#pyton function

def greet():
    print("hello,python")
    greet()

    #function with parameters
    #parameters allows to pass value in a function

    #syntax
    #def function_name(parameter1,parameter2):

def greet(name):
        print(f"hello,{name}")

greet("alice")
greet("solo")

#function with return value
#a function can return a value using return statement

def add(a,b):
      return a+b

result=add(5,3)
print(result)

#function with default parameters
#you can give a default value to a parameters

#scopes in variable

x=12

def my_function():
    y=5
    print(x,y)

my_function()
print(x)


#OOPs In Python
#Object Orientation Programming system
#class and object
# A class is a blueprint 
# An object is like a real thing made from the blueprint

#class
class car:
    def __init__(self,brand,colour):
        self.brand=brand 
        self.colour=colour

    def drive(self):
        print(f"{self.colour}{self.driving}is driving🚗")

        #objects

car1=car("BMW","black")
car2=car("tesla","white")

car1.drive()
car2.drive()

            #Array
#array is a collection of items of same type
#unlike list arrays store elements of same data type which makes them more efficient for large data
#python doesnt have built in array type like other language, but we can use the array module like numpy
 
import array

#create an array for integers
numbers = array.array("i",[1,2,3,4,5])
print(numbers)

from numpy import random 

x=random.randint(100)
print(x)


x=random.rand()
print(x)
print(type(x))
 #1d array
[1,2,3,4,5]
#2d array
[[1,2,3],
 [4,5,6]]
#3d array
[[[1,2,3],
  [4,5,6]]
  [[7,8,9],
   [[10,11,120]]]]

x=random.randint(100,size=(5))
print(x)


x=random.randint(100,size=(3,5))
print(x)

x=random.randint(100,size=(2,3,5))
print(x)

x=random.randint(100,size=(2,2,3,5))
print(x)

x=random.choice([4,5,6],size=(5))
print(x) 


#pandas 
 #pandas is a python library design for data manupulation and analysis
#the name panda comes from panel data,which refers to multi dimensional structured dataset
#it is built on top of numpy. so it supports fast mathematical calculation
#widly use in data science,ml, finance, statics and research
  
  #series and data frame

  #series
  #a one dimensional labeled arry
  #each value has associated index
  #similar to list or numpy array but with index labels

import pandas as pd

data=[10,20,30,40]
s=pd.series(data)

print(s)

#data frame
#A two dimensional data structure(rows+coloum)
#similar to an excel spreadsheet or SQL table
#each column is a series and all columns together form a dataframe

data={
    "name":["Alice","Bob","charlie","david"],
    "Age":[24,22,32,25],
    "city":["Delhi","mumbai","chennai","kolkata"]
}

df=pd.DataFrame(data)

print(df)

import numpy as np

arr=np.array[1,2,3,4,5]
s=pd.series(arr)

print(s)
#useful when u already have numerical data in array and want pandas texture like labels and operations

#from a dictionary
data= {"maths":50, "science":65, "english":85}
s=pd.Series(data)
print(s)

#Project
import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def remove_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to remove!")

def update_task():
    try:
        selected = listbox.curselection()[0]
        new_task = entry.get()
        if new_task != "":
            listbox.delete(selected)
            listbox.insert(selected, new_task)
            entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Updated task cannot be empty!")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to update!")

def exit_app():
    root.destroy()

# GUI setup
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x400")  # Corrected from "400*400" to "400x400"
root.config(bg="#f5f5f5")

# Input field
entry = tk.Entry(root, width=30, font=("Arial", 14))
entry.pack(pady=10)

# Buttons
btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Add Task", width=10, command=add_task).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Remove Task", width=10, command=remove_task).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Update Task", width=10, command=update_task).grid(row=0, column=2, padx=5)
tk.Button(root, text="Exit", width=10, command=exit_app).pack(pady=5)

# Task List
listbox = tk.Listbox(root, width=40, height=10, font=("Arial", 12))
listbox.pack(pady=10)

root.mainloop()
