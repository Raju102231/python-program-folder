'''
Write  a  function  to  return  distinct  vowels  of  the  string  without  using  set

1) Let  input  be   RaMA  rAo
    What  is  the  output ?  ---> AO

2) Same  as   prog12a  with  minor  changes

3) What  does  'hyd' . upper()  do ? ---> Returns  'HYD'
'''
def   distinct_vowels(a):
	How  to  return  string  with  distinct  vowels
# End  of  the  function	
How  to  read  mixed  case  string  
How  to  call  distinct_vowels()  function
How  to  print  the  result

#====================================================================
''''''# Write  a  function  which  returns  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
def  has_duplicates(??):
    return  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
# End  of  the  function
How  to  read  list
How  to  call  has_duplicates()  function
How  to  print  the  result  i.e. True / False'''
def duplicate(s):
    s1= set(s)
    if len(s)!=len(s1):
        return True
    else:
        return False

list1 =(input("enter the list element by spaces =")).split()
duplicate(list1)
result = duplicate(list1)
print(result)
#=======================================================================================
# chr()  function  demo  program
print(chr(65))  #  Converts  unicode  value  65  to  'A'
print(chr(90))  # Z
print(chr(97))  # a
print(chr(122)) # z
print(chr(48))  # 0
print(chr(57))  # 9
print(chr(36))  # $
#print(chr(32)) its no there any unicode values start from 48 
#=====================================================================================
# len()  function  demo  program  (Home  work)
print(len('Hyd'))  # 3
print(len('Rama Rao'))  # 8
print(len('9247'))   # 4
print(len('+-$'))   # 3
print(len(''))   # 0
print(len(' ')) #1
print(len('A2#')) #3
'''print(len(3456))
print('Sec'. len())'''
#==================================================================================
'''0      1       2        3      4       5       6       7
R      a      m        a               R       a       o
-8    -7     -6      -5     -4      -3     -2      -1'''
a = 'Rama Rao'
print(a [ 0: 7 : 2]) #Rm a
print(a [ : 7]) # Rama Ra
print(a [2 : 4]) # ma 
print(a [2 : ]) # ma Rao
print(a [ : 4 ]) #Rama
print(a [ : : 2])  #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-6 : -1]) #ma Rao
print(a [-6 : ]) # ma Rao
print(a [: -4 : -1]) #oaR
print(a [-3 : -1])#Ra
print(a [-3 : ]) #Rao
print(a [ : : ]) #Rama Rao
print(a [ : ]) #Rama Rao
print(a [ : : -1]) # oaR amaR
print(a [ : : -2])  #  a[-1 : -9 : -2]  --->  string  from  indexes  -1   to  -8  in  steps  of   -2  i.e. oRaa
print(a [ -2 : : -2])#a mR
print(a [2 : 8])    #
print(a [2 : 8 : -1])
print(a [ : -6 : -1])#oaR a
print(a [2 : -3])   #ma
print(a [1 : 6 : 2])#aaR
print(a [ : -5 : -5])#o
print(a [2 : -5]) #m
print(a [2 : -5 : 2])#m
print(a [ : 0 : -1])#oaR ama
print(a [-5 : 0 : -2])#aa
#==============================================================================================







