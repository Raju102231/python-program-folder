# return  statement  demo  program
def  f1():
	print('f1  function')
	return  25  
	print('Hello') 
# End  of  the  function
print('Begin')
x =  f1() 
print(x) 
print('End')
#============================================================================================================
# Find outputs  (Home  work)
def   f1():
	print('Hyd')
	print('Sec')
	print('Cyb')
# End  of  the  function
print('Begin') 
x = f1()  
print(x) 
print(type(x))  
print('End')
#=============================================================================================================
# Find  outputs  (Home  work)
def  f1():
	return   10 , 20 , 30
# End  of  the  function
x = f1()
print(x)
print(type(x))
a , b , c =  f1()   
print(a)
print(b)
print(c)
print('for  loop')
for  x   in   f1():
	print(x)
#==============================================================================================================
# Find  outputs
def    f1():
	return  10
	return  20
	return  30
# End  of  the  function
print('Begin')
x = f1()  
print(x)
print('End')
return   100
#=========================================================================================================
# Find  outputs
f1() 
def   f1():
        print('Hello')
print(f1())  
print(f1)
#=============================================================================================================
# Find  outputs  (Home  work)
print('Hello')
def  f1():
        print('f1  function')
# End  of  the  function
print('Hi')
print(f1())
print(f1)
print('Bye')
#=============================================================================================================
#  Find  outputs
def    f1():
        print('Hyd')
        print('Sec')
        print('Cyb')
# End  of  the  function
print('Begin')
print(type(f1))
print(id(f1))
print('End')
#============================================================================================================
# This  is  not  a  home  work
# Can  function  of  a  program  be  called  from  a  different  program ?
def  f1():
	print('Function  of  prog7a')



'''
py  prog7a.py
What  are  the  outputs ?  ---> No  outputs  becoz  function  f1()  is  not  called
'''
#=====================================================================================================
# Find  outputs
def  f1():
		print('f1  Function')
		f2()
f2()		
def  f2():
		print('f2  function')
f1()
#======================================================================================================
# Find  outputs
How  to  import  function  f1()  from  prog7a 
def   f1():
	print('Function  of  prog7c')
How  to  call  function  f1()   of  prog7a
How  to  call  function  f1()   of  prog7c (i.e. current  program)
prog7a . f1()
#=======================================================================================================
# Find  outputs (Home  work)
def  f1():
	print('No-argument  function')
def  f1(x):
	print('Single  argument  function  : ' , x)
def  f1(x , y):
	print('Two  argument  function : ' , x , y)
def  f1(x , y , z):
	print('Three  argument  function : ' , x , y , z)
f1(10 , 20 , 30)
f1(40 , 50)  
f1(60)  
f1()
#=========================================================================================================
#  Find  outputs (Home  work)
def   add(a , b):
        return  a + b
#End  of  the  function
print(add(10 , 20))  #  30
print(add('Hyder' , 'abad'))
print(add(10.8 , 20.6))
print(add(True , False))
print(add(3 + 4j , 5 + 6j))
print(add(25 , 10.8))
print(add([25 , 10.8 , 'Hyd'] , [True , None , 3+4j , 'Sec']))
print(add(10 , '20'))
#=========================================================================================================
# Modify  following  program  such  that  every  function  should  be  executed
def  f1():
	print('No-argument  function')
def  f1(x):
	print('Single  argument  function  : ' , x)
def  f1(x , y):
	print('Two  argument  function : ' , x , y)
def  f1(x , y , z):
	print('Three  argument  function : ' , x , y , z)
#====================================================================================================
'''
Write   a  function  to  test  a  number  is  prime  (or)  not.
1) What  is  a  prime  number ?  --->  A  number  without  divisors  except  1  and  itself

2) Let  input  be  25
    What  is  the  range  of  divisors ? --->  i = 2 , 3 , 4 , 5 , 6 , .... 12

3) Let  input   be  11
    What  is   the  range  of  divisors ? ---> i = 2 , 3 , 4 , 5 

4) What  should  be  done  when  'i'  is  not  a  divisor  of  input  number ?  ---> Move  to  the  next  element  of  range  object

5) What  should  be  done  if  'i'  is  a  divisor  of  input  number ?  --->  return   False

6) What  should  be  done  if  there  are  no  divisiors  to  input  number  ? --->  return  True  outside  the  loop
'''
def   prime(n):
	return  True  when  'n'  is  prime  number  and  False  otherwise
'''
1) prime(25)  --->  
    How  many  times  is  for  loop  executed ?  --->  

2) prime(11) --->  
    How  many  times  is  for  loop  executed ?  ---> 

3) prime(2) ---> 
    How  many  times  is  for  loop  executed ?  ---> 

4) prime(49) --->  
    How  many  times  is  for  loop  executed ?  --->
'''
How  to  read  an  integer  number
if  input  is  invalid:
	print('Invalid  input')
elif  'n'  is  prime  number:
	print('Prime  number')
else:
	print('Composite  number')
#===================================================================================================================
# Find  outputs  (Home  work)
def   disp(empno , ename , sal):
        print(F'Emp  Number  :  {empno} \t  Emp Name  :  {ename} \t  Salary  :  {sal}')
# End  of  the  function
disp(25 , 'Rama  Rao' , 10000.0)
disp('Sita' , 20000.0 , 35)
#==================================================================================================================
def   f1():
	write  logic
Read  inputs
Call  the  function
print  the  results