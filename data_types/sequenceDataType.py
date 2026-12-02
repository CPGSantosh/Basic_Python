# string; the data which contains character or word inside double codes is know string
"""
Doc string
"""
# Example:
hello = """case"""
# print(hello)      output:case
# name="yubraj"
# print(name)
# print(type(name))

# weight=a23.3
# print(weight)
# print(type(weight))

# age=14
# print(age)
# print(type(age))



#==============string function Question================
# 1. case_conversion:
# a.upper():it converts all the character in upper case

#example:
# name = "yubraj cpg"
# print(name.upper())
# txt=name.upper
# print(txt)
# print(type(name))

# b.lower()case: it converts all the character i lowercase.

#example:
# name = "YUBRAJ CPG"
# print(name.lower())

# through varaible container we can write this:
# txt = name.lower()=====here,txt is a variable
# print(txt)


#c.title(): it coverts each first letter capital.

#example:
# collageName = "patan multiple campus"
# print(collageName.title())

# d.capitalize():it converts first word first letter capital.
#example:
# Exp = "example"
# print(Exp.capitalize())  ====output==Example

#swapcase: it convertsthe lower case character to highercase charcter to lowercase.
#example:
# txt = "xaViEr"
# print(txt.swapcase()) output:XAvIer



#Escape charcter:
# a.\n,\t
#\n; IT BREAKS THE LINE.

# Example
# txt = "yub\nraj"
# print(txt)

# \t:it provides one tab swapcase
#Example;
# num = "Lap\ttop"
# print(num)


# ==========classs 4=============

# Memory interning: if the value of two varaible are identical(same) then it stores in same memory location.
# =========Example=======

# num = 5
# n = 6
# print(num)
# print(n)

# print(id(num))
# print(id(n))


# ==========Taking input from user======
# name = input("Enter your name:")
# print("my name is", name)

# age = int(input("Enter your age:"))
# print("my age is", age)

# weight =float(input("Enter your weight;"))
# print("my weight is",weight)

# print(type(weight))



# =========Searching method===========find

#  , index, count,endswith, startwidth=========

#1. find()=it is use to fi222nd index of a character if not found then return -1.

# Example
# name = "I love python programming"
# print(name.find("python"))  output=7
# print(name.find("e"))           output=5
# print(name.find("q"))            output=-1

#2. Index():It is also used to find index of a chatrcter but if charcter is not found then it written error.
# Example
# name = "i love python "
# print(name.index("p"))  output=7
# print(name.index("s"))     output=error

# Note:1  variable ko vitra function() use garda dot lagauna parxa

        # 2   Indexing always start from 0 and counting always start from 1


#3.count: it counts how many times the search charcter repeated...

# Example
# name = "i love python programming"
# print(name.count("m"))    output=2
# print(name.count("s"))    output=0

#4. startswith: it check wheather the first letter is correct or not

# Example
# name = "yubraj"
# print(name.startswith("y"))  output=true
# print(name.startswith("s"))    output=false

# 5. endswith:
# name = "yubraj"
# print(name.endswith("j"))
# print(name.endswith("b"))







