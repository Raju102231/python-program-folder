#  Variable  number  of  arguments  demo  program
def   f1(*t):
	print(t)  
	print(type(t))
	print(len(t))
	print()
# End  of  the  function
f1(10 , 20 , 15 , 18)  # ( 10,20,15,18)
#class tuple
#4
#
f1() #() empty tuple
# class tuple
#0
f1([10 , 20] , (30 , 40 , 50) , {60 , 70 , 80 , 90})#([10 , 20] , (30 , 40 , 50) , {60 , 70 , 80 , 90})
#class tuple
#3
#
f1('Hyd') #  ('Hyd')
#1
#class tuple
tpl = (100 , 200 , 150) #(100 , 200 , 150)
#class tuple
#3
f1(tpl)# (tpl)
#1
#class tuple
#
#f1(t = (10 , 20 , 30)) error because keyword aruguments not allowed in var arg pa
#======================================================================================================================
def  f1(a , b , c = 25 , d = 'Hyd' , e = [10 , 20 , 30] , f = (40 , 50 , 60)):
        pass
def   f2(x , y , z):
	pass
def   f3(x , y , z = 10.8):
	pass
#End of the function
#print(f1 . _defaults_)                # a,b should have values for non defaults so c = 25            
print(type(f1 . _defaults_))          #< class 'default'>
print(f2 . _defaults_)                 # None
print(type(f2 . _defaults_))            # class None type
print(f3 . _defaults_)                   # 10.8
#===============================================================================
'''
Write  a  function  to  concatenate  strings  passed  to  the  function ? (Home  work)
1) tpl = ('Hyd' , 'is' , 'green' , 'city')
    ' ' . join(tpl) = 'Hyd  is  green city'
	
2) tpl = (1 , 2 , 3)
    '' . join(tpl)  raises  error
'''
def  concat(*a):
	return ' '.join(a)
# End   of  the   function
print(concat('Sankar', 'Dayal', 'Sarma'))  # Sankar Dayal Sarma
print(concat('Hyd', 'Is', 'Green', 'City')) # Hyd Is Green City
print(concat('Python', 'Is', 'A', 'Great', 'Language')) # Python Is A Great Language
print(concat()) #()
print(concat('Python'))# Python
print(concat(1, 2, 3)) # 1 2 3
#===========================================================================================
# Find  outputs (Home  work)
def    f1(*a , b):
	print(F'a  :  {a}   \t   b  :  {b}')
# End  of  the  function
f1(10 , 20 , 30 , b = 40)  # a: (10,20,30)
f1(50 , b = 60) # a : (50,)  b : 60
f1(b = 70)  # a : ()     b : 70
#f1(b = 10 , a = (20 , 30 , 40)) # b is cluprit ka
#f1(b = 10 , (20 , 30 , 40))  #  b = 10 is keyword
#f1()  # here keyword arugument is missing
#f1(10 , 20 , 30 , (10 , 20 , 30))
#f1(10 , 20 , 30 , 40)
#f1(25)  # error because there is keyword argument is missing
f1(10 , 20 , 30 , b = (10 , 20 , 30))  # a : (10,20,30)  b : (10,20,30)
#=============================================================================
#Find  outputs (Home  work)
def   f1(a , *b , c):
    print(F'a  :  {a}  \t  b  :  {b}  \t  c  :  {c}')
# End  of  the  function
f1(10 , 20 , 30 , 40 , c = 50) # a : 10 b: (20,30,40) c:50
f1(60 , 70 , c = 80)#  a : 60 b :(70,)  c : 80
#f1(90 , c = 100)   # here error
#f1(a = 1 , 2 , c = 3) here a is cluprit
#f1(1 , 2 , 3) # keyword arugument is not assigned
#f1(a = 1 , b = 2 , c = 3)  here b = 2 of keyword arugument
#f1(a = 25 , 100 , 200 , 300 , c = 35) error ka
#==========================================================================
# Which  of  the  following  are  valid  ?  (Home  work)
'''def   f1(*a , *b):
    pass      error because there  two stars'''
def  f2(*a , b):
    pass
def  f3(a , *b):
    pass
def  f4(a , b):
    pass
def    f5(a , *b , c):
    pass
'''def   f6( * , a , *b , c):
   pass                           error
def   f7(a , *b , c ,  /):
   pass'''
#=======================================================================
# Find  outputs  (Home  work)
def  f1(a):
    print(a)    #([10 , 20] , {30 , 40} , (50 , 60))
    print(type(a)) # class tuple
    for  x  in a:
        print(x)  # 
        print(type(x))
# End  of  the  function
f1(([10 , 20] , {30 , 40} , (50 , 60)))

'''([10, 20], {40, 30}, (50, 60))
<class 'tuple'>
[10, 20]
<class 'list'>
{40, 30}
<class 'set'>
(50, 60)
<class 'tuple'>'''
#===========================================================================
# Variable  number  of  keyword  arguments  demo  program
def   disp(**a):
    print('Results')
    print(type(a))
    print(a)
    print()
# End  of  the  function
disp(RollNo = 10 , StudName = 'Rama  Rao')
disp(EmpNo = 25 , EmpName = 'Sita' , Salary = 10000.0)
disp(AcNo = 30 , CustName = 'Kiran' , Balance = 20000.0 , Gender = 'm')
disp()

'''Results
<class 'dict'>
{'RollNo': 10, 'StudName': 'Rama  Rao'}

Results
<class 'dict'>
{'EmpNo': 25, 'EmpName': 'Sita', 'Salary': 10000.0}

Results
<class 'dict'>
{'AcNo': 30, 'CustName': 'Kiran', 'Balance': 20000.0, 'Gender': 'm'}

Results
<class 'dict'>
{}'''
#===================================================================================
# Find  outputs  (Home  work)
def  f1(**a):
	print('Results')
	for  k , v   in   a . items():
		print(k , v , sep = ' ... ')
# End  of  the  function
f1(Empno = 25 , Empname = 'Rama  Rao' , Salary = 10000.0 , Gender = 'm')
f1()

'''Results
Empno ... 25
Empname ... Rama  Rao
Salary ... 10000.0
Gender ... m
Results'''
#==================================================================================
# Find  outputs (Home  work)
def   f1(*a):
	print(type(a))
	print(a)
def   f2(**a):
	print(type(a))
	print(a)
# End  of  the  function
f1(25 , 10.8 , 'Hyd' , True)
print()
f2(EmpNum = 25 , EmpName =  'Sita' , Salary = 10000.0)

'''Results
<class 'tuple'>
(25, 10.8, 'Hyd', True)

<class 'dict'>
{'EmpNum': 25, 'EmpName': 'Sita', 'Salary': 10000.0}'''
#=============================================================================
#  Find  outputs (Home work)
def   f1(empno , ename , sal):
	print(F'Emp  Number  :  {empno}  \t  Emp  Name  :  {ename}  \t  Salary  :	{sal}')
def   f2(**a):
	print(a)
# End  of  the  function
f1(empno = 25 , ename = 'Sita' , sal = 10000.0)
#f1(eno = 25 , empname = 'Sita' , salary = 10000.0)   Here keyword arugument is not matching
f2(empno = 25 , ename = 'Sita' , sal = 10000.0)
f2(eno = 25 , empname = 'Sita' , salary = 10000.0)

'''{'EmpNum': 25, 'EmpName': 'Sita', 'Salary': 10000.0}
Emp  Number  :  25  	  Emp  Name  :  Sita  	  Salary  :	10000.0
{'empno': 25, 'ename': 'Sita', 'sal': 10000.0}
{'eno': 25, 'empname': 'Sita', 'salary': 10000.0}'''
#================================================================================
# Find  outputs   (Home  work)
def    f1(a ,  *b , **c):
	print(a)
	if   b:
		print(b)
	if  c:
		print(c)
# End  of  the  function
f1(25)
print()
f1('Hyd' , 10 , 20 , 30)
print()
f1(10.8 , 25 , 'Hyd' , True , EmpNo = 12 , EmpName = 'Rama  Rao' , Salary = 10000.0)


'''25

Hyd
(10, 20, 30)

10.8
(25, 'Hyd', True)
{'EmpNo': 12, 'EmpName': 'Rama  Rao', 'Salary': 10000.0}'''
#=======================================================================
#Find  outputs (Home  work)
a = 10
def   f1():
	b = 40
	print('a : ' , a) # 41
	print('b : ' , b)  # 41
	print('c : ' , c)  #31
	print()
# End  of  f1()  function
b = 20
def    f2():
	a = 50
	print('a : ' , a) # 50
	print('b : ' , b) # 22
	print('c : ' , c) # 32
# End  of  f2()  function
c = 30
print('a : ' , a)  #40
print('b : ' , b)  # 20
print('c : ' , c)  # 30
print()
a +=  1 # 41
b +=  1 # 21
c +=  1 # 31
f1()
a +=  1 # 42
b +=  1 # 22
c +=  1 # 32
f2()
print('Bye')
#=============================================================================
# Find  outputs (Home  work)
def   f1():
	a = 20
	print(a) # 20
	a += 1   # 21
#End  of  the  function
a = 10
print(a) # 10
a += 1  # 11
f1()    #
print(a) #  11
#========================================================================
# Find  outputs  (Home  work)
def   f1():
	a = 20
	print(a) # 20
	dict = globals() # a : 11
	print(dict['a']) # 11
	a = 30
	dict['a'] = 40
#  End  of  f1()  function
a = 10
print(a) # 10
a += 1 # 11
f1()
print(a) # 40
#========================================================================
# Find outputs (Home  work)
def  f1():
	a = 40
	b = 50
	c = 60
	print(a , b , c) # 40 50 60
	dict = globals()
	print(dict['a'] , dict['b'] , dict['c']) # 10 20 30
	dict['a'] = 100
	dict['b'] = 200
	dict['c'] = 300
def  f2():
	print(a , b , c)  # 100 200 300
# End  of  f2  function
a = 10
b = 20
c = 30
f1()
f2()
#=========================================================================
#  Find  outputs (Home  work)
def  f1():
        global  a
        a = 10
        print(a)  # 10
        global  b
        b = 20
# End  of  f1()  function
f1()
print(a) # 10
print(b) # 20
#=======================================================================
# Find outputs (Home  work)
def  f1():
        global  a
        print(a) # 11
        a += 1  # 12
def  f2():
        global  a
        print(a) #11
        a += 1  #12
# End  of  the  function
a = 10
print(a) # 10
a += 1 # 11
f1()
print(a) # 11
a += 1  # 12
f2()
print(a) # 12
#==========================================================================
# Find outputs (Home  work)
def  f1():
	global   a
	a = 10
	print(a)  # 10
	a = 20
def  f2():
	a = 30
	print(a) # 30
def  f3():
	print(a) # 10
	globals()['a'] = 40
# End  of  the  function
f1()
f2()
f3()
print(a)  # 40