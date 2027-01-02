'''
TOKENS --> Tokens are the building blocks for a script..
Keywords,Literals,Identifiers,Punctuations,Variables,Operators..
There are 35 Keywords in python, which have their own meaning..
if,else,for,while,True,False,None..
All keywords are lower case except True,False,None..

Variables --> It is a storage placeholder or it is a named memory location which holds the value..
We can even use underscore as a variable.We can start with upppercase,lower cases
but we cannot start with a number,symbol,we also cannot have spaces in between

name = "Tanusri"
place = "Vizag"
batch = "DA-VSP-010"
age = 21
print(name)
print(age)
print(place)
#1batch = 'marvel' # you cannot use numbers
#%batch = 'tony' # you cannot use symbols
#email id = 'thanusripotnuri@gmail.com' #we use underscore to combine multiple words
#print(email_id)
_ = 5
print(_)
#True = 40 # you cannot use keywords as variable names
#print(True)

#Multiassignment of variables
a=10
a,b=a,'codegnan'
print(a,b)
print(a)
print(b)
#a,b=10,4,'pull' #value error
#print(a)
#a,b=b,a
#print(a)
#print(b)
#a,b=b,a;print(a)
a,b,c,d=9,4,'vizag',True
print(d)
a,b,c,d=9,4,'vizag',true #raises a name error
print(d)

#Identifiers --> Identifiers are names given to variables,functions,classes,modules...
#They also follow the rules of variables....
a,b,c="codegnan",8,6
print(a)



#Literals,Punctuators,operators...


#Literals --> These are the constants assigned to a variables
name="tanusri"
age=20
price=45,20
validation=True
print(type(age))
print(type(validation))

#Punctuations --> They help us in storing data --> (),{},[]
#[] --> Lists,() --> Truples,{} --> dictionaries and sets

#Operators -->Operators perform operations over operands
# +,-,*,/,**,% (modulus), //

price = 1250
discount = 0.10
tax = 0.05
bill = (price -(price*discount))
final_bill = bill + (bill*tax)
print(final_bill)


#Datatypes --> Built-in datatypes --> Numeric, Boolean
#None type, Sequences (collections) --> strings, lists, Truples, Sets, Dictionaries
#(Mapping)
#python by default alloes type (Implicit)

#Numeric --> int, float, complex 
#integer --> fixed quantities 
age=22
print(age)
print(type(age))

#float --> discount,prices,temp,pressure,humidity...
discount = 0.5
temperature = 33.5
rainfall = 12.3
humidity = 2.5
print(discount)
print(type(discount))


#Complex --> complex is a combinations of real and imaginary
data = 2+i4
# cannot be used since we cannot start a variable with number # i4 can be used but we avoid to prevent name error
print(data)
#we need to use j instead of i
data = 3+2j
print(data)
print(type(data))


#Boolean --> validation True/false
valid = True
print(valid)
print(type(valid))


#Typecasting --> converting one to another type
#int --> float,complex,bool
#every built-in data is a built-in function
age=5
b=float(age)
print(b)
print(type(b))
c=float()
print(c)
d=complex(age) #converting the complex type...
print(d)
e=bool(age) #bool(anything) --> True, bool(nothing) --> False
print(e)
print(type(e))

d = 45
print(d)


price = 100
age = 45
print(age)
print(type(age))


#Typecasting float --> int,boolean,complex

temp=23.6
print(type(temp))
print(temp)
print(int(temp))
print(type(int(temp)))
print(bool(temp))
print(type(bool(temp)))
print(complex(temp))
print(type(complex(temp)))


#Typecasting boolean --> int,float,complex

fact=True
print(fact)
print(type(fact))
print(int(fact))
print(type(int(fact)))
print(float(fact))
print(type(float(fact)))
print(complex(fact))
print(type(complex(fact)))


#Typrcasting complex --> int,float,boolean

value=2+3j
print(value)
print(type(value))
print(int(value.real))
print(type(int(value.real)))
print(float(value.real))
print(type(float(value.real)))
print(bool(value.real))
print(type(bool(value.real)))

Numeric datatypes ----> int,float,complex
boolean ----> True/False

#boolean ----> validation and checking cases
password=True
print(type(password))
#
a=int(password)
print(a)
print(type(a))
b=float(password)
c=complex(password)
print(b,c)
d= bool(password)
print(d)
print(2+4.5+True+35+2+5j) #int,float,bool,complex performs the arthematic operations

#Sequence Types ---> Lists, Strings,Truples,Sets,Frozensets,Mapping(Dict)
#sequence is a collection of objects(same/different)
#Lists ---> List is mutable,ordered,indexed,heterogenous sequences type
#we enclose it by square brackets, we seperate by commas

sub=['python',1.5,'mysql',1.5,'Aptitude']
#print(sub)
#print(type(sub))
#print(len(sub)) #len() which returns the num of items in a collection
#print(sub[1])   #indexing strats at 0 and ends at len[sub]-1
#Mutable --> We can modify the elements in the collection
#sub[1]="Learning"
#print(sub)

#Typecasting for above lists---> int,float,complex,bool
a=int(sub)
print(a)       #we cannot change the list into int,float,complex but we can change it into bool
d=bool(sub)
print(d)
e=bool([])
print(e)

#Strings --> Sequence of unicode characters, where we use single,double
name="Codegnan"
place="Vizag"
print(name)
print(type(name))
print(len(place))
print(name[2])

name='578256'   
print(int(name))
print(float(name))
print(bool(name))
print(complex(name))
#print(type(name))
d='1.5'
c= float(d)
print(type(d))
e='[1, 2, 4]'
print(str(e))
print(len(e))

#Truple---> its is indexed,ordered,immutable sequence, we can use parenthesis
#to denote the data....(coordinates,directions)

data=(1,3,5,"tanu")
print(int(data))
print(float(data))
print(bool(data))
print(str(data))
print(list[data])

#Sets,Frozensets and mapping (Dictionaries)

#sets ---> a set is a unique collection of similar or disimila

data=set()
print(data)
print(type(data))
print(len(data))
data= set([1,5,6,9,4,6])
print(data)
print(len(data))
sub={'maths','python'}
print(sub)
print(type(sub))
#Typecasting-->set-->int,float,bool,complex,str,list,truple,....
#b=int(data)
#print(b)
c=bool(data)
d=str(complex(float(int(bool(set())))))
print(d)
print(type(d))

f=list({1,5,2,1,5,3})
print(f)
print(type(f))
f=tuple({2,2,1,3})
print(f)
print(type(f))
t=str({2,4,6,8})
print(t)
print(type(t))
print(len(t))

#Frozenset--> Frozensetsre immutable,unindexed,unique values only
g= frozenset([1,3,5,1,7])
print(g)
print(type(g))
print(len(g))
d= set(g)
print(d)
h= str(g)
print(h)
print(len(h))

#Mapping obj
#key_value pairs,keys,must be unique and indexed by keys

user={'id':'CGV0304',
      'name':'tanu',
      'age':'20'};
print(user)
print(len(user))
print(user['id'],user['name'])

#Typecasting for dictionaries--->

#comments--->Single line comments--->#
#Multi line comments(doc string)--->triple single quotes
#operators---->operators perform operations over operators
#Arthematic operators--->+,-,*,/(float division),//(float)
#comparision operators---->
#assignment operators--->
#logical operators--->
price=44
quantity=2
print(price*quantity)
print(price/2)
print(price//2)
print(price%2)
print(price**2)


print(45>35)
price=1500,max_price=5000
print(max_price<price)


#Assignment operators ---> These operators help us to assign,update the values(=,+=,*=,/=,//=,**=)
x,y=5,30
x+=y
print(x)
print(y)
#print(x-=y) is syntaxerror

name,sub='tanu','java'
print(name,sub)
name+=sub
print(name)
print(sub)

place,city='pune','Vizag'
a=place>city
print(a)

#ASCII VALUES ASSIGNED RESPECTIVELY

print(ord('a'))
print(ord('A'))
print(ord('z'))
print(ord('Z'))


#Logical operations ---> they rely on multiple conditions --->AND,OR,NOT
#AND --->Both the conditions has to be satisfied
#or --> one of the condition has to be satisfied
#NOT--> interchangable

sub,branch,age,marks='python','data analytics','22','90'
print(70>32 and sub>branch)
print(age>=marks or sub<branch)


#Membership operators ---> check for the existance in the collection
#in,not in
stu='Tanu'
batch=['sree','Tanu','likki']
print(stu in batch)
print(50 in {1,2,50})
print('20' in '205')
print('name' in {'name':'codegnan'})

#Input Formating--> accept input from user --> input()

name= input("enter a value") # promt is a must inside the input for it to print value in the output
print(name)
print(type(name))
#input() function can access any type but the output will only be in string
#integer input
name=float(input("enter a value:"))
print(name)


#price as 300, discount is 10%, gst 5% what is

price=float(input("enter a value:"))
discount=float(input("enter a discount:"))
tax=float(input("enter a tax:"))
discount_price=price-(price*discount)
final_price=discount_price+(discount_price*tax)
print(final_price)

#multiple integer inputs
#space seperated values using split() and comma seperated if split(',')

age,score,marks=map(float,input().split())
print(age)
print(score)
print(marks)

#group of strings
name,sub =map(str,input("enter:").split())
print(name,sub)

#list of mapping

names= tuple(map(str,input("enter:").split()))
print(names)


#identity operators--> these are operators will help us to verify
#identity of an object-->refer memory location
#is,is not
a=25
b=25
print(id(a))
print(id(b))
print(a is b)


a=[1,2,3]
b=a
#print(b)
#print(id(a))
#print(id(b))
#print(a is b)
c=[1,2,3]
print(a==c)
print(id(c))
print(id(a))
print(a is c)
'''
#Bitwise operators: performs bitwise operations--> &,|,^






