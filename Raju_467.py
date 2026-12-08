x = float(input("enter the electricity used by the household= "))
if x<100:
	print("low consumption  by household")
elif 100<x>300 or x==100 or x==300:
	print("medium consumption by household")
elif 301<x>500 or x==301 or x ==500:
	print("high consumption by household")
else:
	print("very high consumption by household")
#=====================================================================================
#===================================================================================
surname=eval(input("enter the login details of ID of the user"))
password = eval(input("enter the login details of the password"))
surname1='sssdp'
password1= 'sairam'
if surname==surname1 and password==password1:
	print("Login successful!"),
	print("welcome to python")
else:
	print("Invalid username or password")
#==========================================================================================
#========================================================================================
employee = eval(input("enter the product you want(enter in single code)  press 'laptop	'mouse' 'keyboard 'monitor 'printer= "))
product = eval(input("enter word check= 'check' for available product"))
check1 = 'check'
a=['laptop','mouse', 'keyboard' ,'monitor' ,'printer']
laptop1='laptop'
mouse1 ='mouse'
keyboard1 = 'keyboard'
monitor1= 'monitor'
printer1 = 'printer'
if laptop1==employee:
	print("True available")
elif mouse1==employee:
	print("True available")
elif keyboard1 == employee:
	print("True available")
elif monitor1 == employee:
	print("True available")
elif printer1==employee:
	print("True available")
else:
	print(" you have choosen incorrect product")
if check1==product:
	print(  "available product =",a)

