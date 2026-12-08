# Find  outputs  (Home  work)
def    f1(a , b , c):
          print(F'a  :  {a}    \t  b  :  {b}  \t  c :  {c}') # a:10 b:20 c:30
# End  of  the  function      
f1(a = 10 , b = 20 , c = 30)            
f1(25 , 10.8 , 'Hyd') #a  :  25    	  b  :  10.8  	  c :  Hyd
f1(b = 40.7 , a = 50.2 , c = 60.5) #  a  :  50.2    	  b  :  40.7  	  c :  60.5
f1(c = 'Hyd' , b = 'Sec' , a = 'Cyb') # a  :  Cyb    	  b  :  Sec  	  c :  Hyd
f1(c = 3 + 4j , a = True , b = None) # a  :  True    	  b  :  None  	  c :  (3+4j)
f1(25 , c = 10.8 , b = 'Hyd') # a  :  True    	  b  :  None  	  c :  (3+4j)
# f1(a = 100 , 200 , 300)  its an error because positional argument cannot be after key word
#f1(True , None , b = 'Hyd') error
#f1(10 , 20 , x = 30) error by function defined a b c and here x = 30
# f1(10 , 20)  here one element c is missing 
#===========================================================================================
# Find  outputs (Home  work)
def    disp(empno , ename , sal):
        print(F'Emp  Number : {empno:4}  \t  Emp  Name : {ename:15}  \t  Salary : {sal}')
# End  of  the  function
disp(25 , 'Rama Rao' , 10000.0)
disp(ename = 'Sita' , sal = 20000.0 , empno = 35)
x = 'Rama  Rao'
y = 30000.0
z = 20
disp(x , y , z)
#======ans======================================================================================
Emp  Number :   25  	  
Emp  Name : Rama Rao         	  
Salary : 10000.0
Emp  Number :   35  	  
Emp  Name : Sita             	  
Salary : 20000.0
Emp  Number : Rama  Rao  	  Emp  Name :         30000.0  	  Salary : 20
#==================================================================================================
#  Tricky  program
# Find  outputs (Home  work)
def    f1(a , b , c):
	return  a + b * c
#end  of  the  function
print(f1(3 , 4 , 5))
print(f1(*[6 , 7 , 8]))
#print(f1([6 , 7 , 8]))  # invalid
print(f1(*{1 : 2 , 3 : 4 , 5 : 6}))
print(f1(**{'c' : 2 , 'b' :  4 , 'a' : 6}))
#print(f1({'c' : 2 , 'b' :  4 , 'a' : 6})) # invalid
print({**{'c' : 2 , 'b' :  4 , 'a' : 6}})
#print(f1(**{'c' : 2 , 'a' : 4 , 'x' : 6})) # here invalid key word
#print(**{'c' : 2 , 'b' :  4 , 'a' : 6})  # here invalid key word argument
#===============================================================================
# Identify  Error (Home  work)
a = [10 , 20 , 15 , 5 , 12]
#print(25 , 10.8 , 'Hyd' , separator = '\t') # invallid separator
#print(25 , 10.8 , 'Hyd' , endofline = '\t') # invalid key word
#print(25 ,  sep = '\t' , 10.8 , end = '\t' , 'Hyd')
#=============================================================================
# Keyword  only   arguments  demo  program
def   f1(* , a , b):
        print(F'a  :  {a}  \t  b :  {b}')
# End  of  the  function
f1(a = 10 , b = 20) # a:10 b:20
f1(b = 30 , a = 40) # a :40 b:30
#f1(50 , 60) positional argument not assign
#f1(70 , b = 80) it should after the keyword argument
#f1(a = 15 , 25)
#===============================================================================
#Find  outputs (Home  work)
def  f1(a , * , b , c):
        print(F'a  :  {a}  \t  b :  {b}  \t  c  :  {c} ')
# End  of  function
f1(10 , b = 20 , c = 30) #a  :  10  	  b :  20  	  c  :  30 
f1(a = 40 , b = 50 , c = 60)# a  :  40  	  b :  50 	  c  :  60
f1(c = 100 , b = 90 , a = 80)#a  :  80  	  b :  90     c : 100
#f1(70 , 80 , c = 90) # positional arugment are two and take one
#f1(70 , 80 , 90) three given but invalid
#f1(c = 15 , b = 25 , 35) here already vale key declared
#==================================================================================
# Identify error (Home  work)
#def   f1(a  , b , *):  here must be function call then only pass will execute
#        pass
#==================================================================================
# Positional  only  arguments  demo  program
def   f1(a , b , /):
        print(F'a  :  {a}  \t  b  :  {b}')
# End  of   the  function
f1(10 , 20)
f1(a = 30 ,  b = 40)
f1(50 , b = 60)
f1(a = 70 , 80)
#=====================================================================================
# Find  outputs (Home  work)
def  f1(a , b , / , c):
        print(F'a  :  {a}  \t  b :  {b}  \t  c  :  {c} ')
# End  of  function
f1(10 , 20 , 30)
f1(40 , 50 , c = 60)
f1(a = 70 , b = 80 , c = 90)
f1(a = 100 , b = 110 , 120)
f1(a = 130 , 140 , c = 150)
f1(160 , b = 170 , 180)
f1(190 , b = 200 , c = 210)
#====================================================================================
# Find outputs(Home  work)
def  f1(a , b , / , c , d , * , e  , f):
        print(F'a  :  {a}  \t  b  :  {b}  \t  c  :  {c}  \t  d  :  {d}  \t  e  :  {e}  \t  f  :  {f}')
# End of the function
f1(10 , 20 , 30 , d = 40 , e = 50 , f = 60)
f1(1 , b = 2 , c = 3 , d = 4 , e = 5 , f = 6)
f1(1 , 2 , 3 , 4 , 5 , f = 6)
f1(10 , 20 , c = 30 , 40 , e = 50 , f = 60)
f1(10 , 20 , 30 , 40 , e = 50 , f = 60)
#======================================================================================
# Identify error (Home  work)
def  f1(/ , a , b ,  c):
        pass
def   f2(a , b , c , *):
        pass
#========================================================================================
# Identify  error  (Home  work)
#def  f4(* , a , b , c , /):here not be /
    #pass
#==================================================================================
# Find  outputs  (Home  work)
#def  f1(x):
#print('1st  function : ' , x)  # Indeneted block error whole def function
##def  f1(y):
#print('2nd  function : ' , y)
#def  f1(z):
#print('3rd  function : ' , z)
#f1(z = 10)
#f1(y = 20)
#f1(x = 30)
#=================================================================================
# Default  arguments  demo  program
def   add(a  , b = 20 , c = 30):
    return   a + b + c                     # indented error
#end  of  the  functiom
print(add(100))  # 100 + 20 + 30 = 150
print(add(100 , 200)) # 100 + 200 + 30 = 330
print(add(100 , 200 , 300)) # 100+200+300= 600
print(add(100 , c = 200)) # 100+200+20 = 320
print(add(c = 100 , b = 200 , a = 300)) # 300+200+100 = 600
print(add(c = 100 , a = 200)) # 100+20+200 = 320
#print(add()) its should be not empty
#print(add(a = 100 , 200)) # invalid
#print(add(100 ,  , 300)) # error its should not empty
#print(add(100 ,  b , 300)) # there should be value
#=====================================================================================
# Identify  Error
#def   f1(a = 10 ,  b ,  c = 20 ,  d): its should be default
#pass
#def   f2(b , d , a = 10 , c = 20): # indented error
#pass
#====================================================================================
#  Find  outputs (Home  work)
def   f1(a = 10):
    print(a)  # indentation must and should
# End  of  the  function
f1(20)  # 20
f1()     # 10
f1(a = 30) # 30
#=======================================================================================
# Find  outputs (Home  work)
def  add(a , b , c = 10 , d = 20):
    return  a + b + c + d  # indentation
# End  of  the  function
print(add(100 , 200)) # 100+200+10+20 = 330
print(add(100 , 200 , 300)) # 100+200+300+20 = 620
print(add(100 , 200 , 300 , 400)) # 100+200+300+400 = 1000
print(add(b = 100 , a = 200))  # 200+100+10+20 = 330
print(add(100 , 200 , d = 300)) # 100+200+10+300 = 610
print(add(d = 100 , a = 200 , b = 300)) # 200+300+10+100 = 610
#print(add(c = 100 , d = 200 , 300 , 400)) # postional arugmnet then keyword error
#print(add(100 , 200 , c = 300 , x = 400)) # here x instead of d keyword
#print(add()) here its should not be empty
#=====================================================================================
#  Find  outputs (Home  work)
def    f1(x = 25):
    return  x  # indentation
def   f2(x):
    return  x      # indentation
# End  of  the  function
print(f1(10)) # 10
print(f1())   # 25
print(f2(20)) # 20
#print(f2()) here missing argument
#======================================================================================
# Find  outputs (Home  work)
def   disp(ch = '*' , n = 4):
    print(ch *  n)     # indentation
# End of the function
disp('-' , 6) #------
disp('$') #$$$$
disp() #****
disp(n = 5) #******
disp(5) #25
disp(n = 7 , ch = '%') #%%%%%%%
disp(7 , '@') #@@@@@@@
disp(7 , n = 6) # 42
#disp(ch = '!' ,  5)  # keyword should be
#========================================================================================
# Find  outputs (Home  work)
def  power(a , b  =  2):
    return  a ** b   # indentation
# End  of the function
print(power(2 , 6)) # 2**6  = 64
print(power(5))  # 25
print(power(b = 3 , a = 4.5)) # 4.5**3= 91.12 something
print(power(3 + 4j)) # 3+4j**2 = -7+24j
print(power(True)) # 1
#def   power(b = 2 , a):
#pass
#=========================================================================================
# Find outputs  (Home  work)
def   add(a , b):
	print('2-argument  function')
	return a + b
def  add(a , b , c):
	print('3-argument  function')
	return a + b + c
def  add(a  = 1 , b  = 2 , c   = 3 , d = 4):
	print('4-argument  function')
	return a + b  + c + d
# End  of  the  function
print(add(10 , 20 , 30 , 40))
print(add(50 , 60 , 70))
print(add(80 , 90))
print(add(100))
print(add())
#==========================================================================================
# Find outputs  (Home  work)
def  disp(a , b):
        print('2-argument function  :  ' , a , b)
def  disp(a , b , c , d):
        print('4-argument  function  :  ' , a , b , c , d)
def disp(a , b , c = 25):
        print('3-argument  function  :  ' , a , b , c)
# End  of  the  function
disp(10 , 20 , 30)
disp(40 , 50 , 60 , 70)
disp(80 , 90)
#============================================================================================
# Find  outputs(Home  work)
def  add(* , a = 10 , b = 20):
        return  a + b
# End  of  the  function
print(add(a = 30 , b = 40))
print(add())
print(add(a = 50))
print(add(b = 60 , a = 70))
print(add(80 , 90))
#================================================================================================
# Find  outputs(Home  work)
#def  add(a = 10 , b , c):
#        pass
def  add( * , a = 10 , b , c ):
        return  a + b + c
# End  of  the  function
print(add(a = 30 , b = 40 , c = 50))
print(add(b = 60 , c = 70))
print(add(c = 80 , b = 90 , a = 100))
print(add(c = 25 , a = 43))
print(add(1 , 2 , 3))
# def  add(a , b = 10 ,  c ,  * , d  , e = 20 , f):
#		pass
#=================================================================================================

