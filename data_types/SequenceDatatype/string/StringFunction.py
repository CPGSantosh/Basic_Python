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

# e..swapcase: it convertsthe lower case character to highercase charcter to lowercase.
#example:
# txt = "xaViEr"
# print(txt.swapcase()) output:XAvIer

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




# ==========Slicing and Indexing============
#variableName[start:end;jump]

# 1.Slicing::it helps to get desired portion of charcter from the string     (hamilai jun chaihiyoteti ,matra tanni kam)

#Positive slicing: in positive slicing we extract certain portion of character using positive index. 

# txt = "i love python programming"
# # print(txt[7:13])     output:python

# print(txt[14:25])
# print(txt[22:25])

# Jump:::jati ota skip garni ho tessma n+1 garni ho: okkk


# print(txt[7:12:3])

# print(txt[0:26:4])

# print(txt[14:25:3])

#Negative slicing:in negative slicing we extract certain portion of character using negative index 

# txt = "puthonndjdfg"
# print(txt[-3:])
# print(txt[-4:])

# print(txt[-2:])   output:fg


# for jumping

# [start:end:jump]

# Method 1

# txt = "python"
# print(txt[-1:-6:-2])
# print(txt[-1:-6:-4])

# method 2
# print(txt[-2]+ txt[0])
# print(txt[-2]+txt[-6])

# ========Indexing=========

# indexing: it helps to obtain specific character from the string.

# example:
# txt = "i love python programming"
# print(txt[12])

# print(txt[-3])


#Validating Function:
# (isalpha,isdigit,isalnum)

#1.isalpha:
# Example
# txt = "python"
# txt1 = "python1"
# print(txt.isalpha())  #output:true
# print(txt1.isalpha())  #output:false

#2 isdigit:
#example:
# txt = "23455"
# txt1 = "344nn"
# print(txt1.isdigit())
# print(txt.isdigit())  output=true

#3 isalnum:
# txt = "3234sun"
# print(txt.isalnum()) 



# =======split==it breaks the string and covert into list..
# example
# txt = "i love python"
# print(txt.split())

# ===strip==

# example

# txt = "    i love python programming "
# print(txt.strip())    #it removes spaces from both side
# print(txt.lstrip()) #it removes spaces from left side 
# print(txt.rstrip()) # it remove spaces from right side.


#===Replace:: it replace the old literal string with new literal string.
# snytax:variableName.replace("old literal string","new literal string")

# txt = "python"
# txt1 = "i love python programming"
# print(txt.replace("python","java"))

# print(txt1.replace("programming","baby"))


# join=== 
#syntax: separator.join(iterable)

# txt = ['i','love','python']
# print( "@ ".join(txt))



