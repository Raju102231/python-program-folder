# Find  outputs  (Home  work)
for  i   in   range(1 , 8):
	print(i)
	if   i % 3 == 0:
		pass
		print('Hyd')
	else:
		print('Sec')
	print('Hello')
# End  of  the  loop
print('Outside loop')

1 ,2,4,5,7       3 6     
sec              hyd
outside loop     outsideloop

#---------------------------------------------------------------------------------------------------------------
for  i   in   range(1 , 8):
	print(i)
	if   i % 3 == 0:
		exit()
	else:
		print('Sec')
	print('Hello')
# End  of  the  loop
print('Outside loop')


1 sec hello 
2 sec hello
3 
outside loop
#====================================================================================================================
'''
Write  a  program  to  search  for  'x'  in  fibonacci  series

1) Let  input  be   10
    What  is  the  output ? --->Not  found

2) Let  input  be   21
    What  is  the  output ? ---> Found

3) Do  not  print  fibonacci  series
'''

n = int(input("enter the number = "))
a =0 
b =1
while a < n: # 0,1,1,2....
    a,b = b,a+b
if a == n:
    print("found ")
else:
    print("not found")
#========================================================================================================================
#  del  operator  demo program  (Home  work)
a = 25
print(a)  
del   a   # Here its already deleted and it wont  print because it doesnot habe reference value
print(a)
#=======================================================================================================================
# Find  outputs  (Home  work)
a = b = c = 25
print(a , b , c)
del   a  # here  object a to 25 reference deleted
print(b , c) (25,25)
print(a)   # error not possible 
del   b  
print(c) #(25)
print(b) #  here  object a to 25 reference deleted
del   c  
print(c) #here  object a to 25 reference deleted

#===========================================================================================================================
#  Can  multiple  objects  be  deleted  with  same  del  operator ?
a , b , c = 25 , 10.8 , 'Hyd'
print(a , b , c)
del   a , b , c
print(a)   # yes multiple object can be deleted
print(b) 
print(c)
#=============================================================================================================================
# Find outputs  (Home  work)
a = [10 , 20 , 15 , 18]
print(a)  
del  a[2]  
print(a) 
del  a
'''print(a) 
print(a[0])   its an error no  nothing is there to present '''
#================================================================================================================================
'''
Write  a  program  to  search  for  an  element  in  the  list  without  using  in  operator  and
print  Found  or  Not  Found  message  (Assume  that  there  are  no  duplicates)

Let  list  be   [10 , 20 , 15 , 12 , 18]
1) What  is  the  output  if  15  is  seacrhed ?  ---> Found  at  index  2

2) What  is  the  output  if  19  is  seacrhed ?  ---> Not  found

3) What  should  be  done  when  'x'  does  not  match  with  the  current  element  of  list ?  --->
																										Compare  'x'  with  next  element  of  list

4) What  should  be  done  when  'x'  matches   with  list  element ?  --->  Print  found   message  along  with  index  and
																													do  not  search  for  'x'  in  rest  of  the  list

5) What  should  be  done  when  'x'   does  not  match  with  all  the  elements  of  list ?  --->  Print  not  found   message

6) Hint: Use  for  loop
'''

n = eval(input("enter the number of the list elements= ")
for x in range(len(n)):
,     if 
