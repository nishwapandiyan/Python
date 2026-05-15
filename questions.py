# ========================================== BASICS ======================================
1.
# print("Hello world");


2.
# name = "Nishwa";
# age = 23;
# college = "VSB";
# print(f"Your Name is {name} ,age is {age},your college is {college}");


3.
# name = input("Enter your name:");
# print(f"Welcome {name}");


4.
# number = int(input("Enter any Number:"));
# print(f"Square = {pow(number,2)}");
# print(f"Cube = {pow(number,3)}");


5.
# num1 = int(input("Enter any Number1:"));
# num2 = int(input("Enter any Number2:"));
# print(f"Sum = {num1 + num2}");


6.
# num1 = int(input("Enter any Number1:"));
# num2 = int(input("Enter any Number2:"));
# temp = num1;
# num1 = num2;
# num2 = temp;
# print(num1,num2);


7.
# num1 = int(input("Enter any Number1:"));
# num2 = int(input("Enter any Number2:"));
# num1 = num1 + num2;
# num2 = num1 - num2;
# num1 = num1 - num2;
# print(num1,num2);


8.#Find the datatype of user input

# n = int(input());
# print(type(n));


9.#Convert float to int and int to float

# n = int(input())
# s = float(input())
# print((float)(n))
# print(int(s))


10.#Convert Celsius to Fahrenheit

# temp = int(input("Enter the temperature in celcius:"));
# farenheit = (temp * 9/5) + 32;
# print(f"It is {farenheit}F")
# celcius = (farenheit - 32) * 5/9;
# print(f"It is {celcius}C")


11.#Perform addition, subtraction, multiplication, and division

# num1 = int(input("Enter number 1:"));
# num2 = int(input("Enter number 2:"));
# total = num1+num2;
# sub = num1-num2;
# mul = num1*num2;
# div = num1/num2;
# print(f"Sum:{total}\n Sub:{sub}\n Mul:{mul}\n Div:{div}");


12.#Find remainder of two numbers

# num1 = int(input("Enter number 1:"));
# num2 = int(input("Enter number 2:"));
# rem = num1 % num2;
# print(f"Remainder:{rem}");


13.#Find area of a circle

# import math;
# radius = int(input("Enter the radius:"));
# Area = math.pi * (radius ** 2);
# print(f"Area:{Area:.3f}");


14.#Find area of a rectangle

# length = int(input("Enter the length:"));
# breath = int(input("Enter the breath:"));
# Area = length * breath;
# print(f"Area:{Area}");


15.#Find simple interest

# principle = int(input("Enter the principle amount:"));
# rateOfInterest = int(input("Enter the interest rate:"));
# timeInYears = int(input("Enter the time in years:"));
# Si = (principle*rateOfInterest*timeInYears) / 100;
# print(f"Simple Interest is:{Si}");


16.#Find compound interest

# principle = float(input("Enter the principle amount:"));
# rateOfInterest = float(input("Enter the interest rate:"));
# timeInYears = float(input("Enter the time in years:"));
# compoundInterest = principle *(1 + rateOfInterest/100)**timeInYears - principle;
# print(f"CompoundInterest:{compoundInterest:.4f}");


17.#Find average of three numbers

# num1 = int(input("Enter number 1:"));
# num2 = int(input("Enter number 2:"));
# num3 = int(input("Enter number 3:"));
# Average = (num1+num2+num3) / 3;
# print(f"Average:{Average}");


18.#Find power of a number using math module

# base = int(input("Enter the number:"));
# exponent = int(input("Enter the number:"));
# print(pow(base,exponent));

# =========================================  CONTROL FLOW =======================================

19.#Check whether a number is odd or even

# num = int(input("Enter any Number:"));
# result = "Even" if num%2 == 0 else "Odd";
# print(result);


20.#Check whether a number is positive or negative

# num = int(input("Enter any Number:"));
# result = "Positive" if num>0 else "Negative";
# print(result);


21.#Find the greatest of two numbers

# num1 = int(input("Enter number 1:"));
# num2 = int(input("Enter number 2:"));
# print("The Greatest of the two number is:",num1) if num1>num2 else print("The Greatest of the two number is:",num2);


22.#Find the greatest of three numbers

# num1 = int(input("Enter number 1:"));
# num2 = int(input("Enter number 2:"));
# num3 = int(input("Enter number 3:"));
# if num1>num2 and num1>num3:
#     result = num1;
# elif num2>num1 and num2>num3:
#     result = num2;
# else:
#     result = num3;
# print('The greatest of the three Number is:',result);


23.#Check whether a year is a leap year

# year = int(input("Enter the year:"));
# if (year % 4 == 0 and year % 100 != 0)  or (year % 400 == 0):
#     print("Leap year");
# else:
#     print("Non Leap year");


24.#Check whether a person is eligible to vote

# age = int(input("Enter the age:"));
# if age>=18:
#     print("Eligible for voting");
# else:
#     print("Not Eligible for voting");


25.#Check whether a number lies between 10 and 50

# num = int(input("Enter any number:"));
# if num >= 10 and num <= 50:
#     print("It lies between 10 and 50");
# else:
#     print("It does not lies between 10 and 50");


26.#Check exam eligibility using attendance and marks

# marks = int(input("Emtr the marks:"));
# attend = int(input("Emtr the atendance(%):"));
# if marks < 70 or attend < 75:
#     print("You are not Eligible for exam");
# else:
#     print("You are eligible for exam");


27.#Check whether a triangle is valid using side lengths

# a = int(input("Enter the side-1:"));
# b = int(input("Enter the side-2:"));
# c = int(input("Enter the side-3:"));
# if a>0 and b>0 and c>0:  
#   if(a+b > c) and (b+c >a) and(c+a >b):
#       print("Valid triangle");
# else:
#     print("Invalid triangle");


# =========================================   LOOPS =======================================

28.#Print numbers from 1 to N

# n = int(input("Enter any number:"));
# for i in range(1,n+1):
#     print(i, end=" ");


29.#Print even numbers between 1 and 50

# start = int(input("Enter the start number:"))
# n = int(input("Enter the ending number:"));
# for i in range(start,n+1):
#     if i%2 == 0:
#         print(i,end=" ");


30.#Find sum of first N natural numbers

# sum = 0;
# n = int(input("Enter the ending number:"));
# for i in range(1,n+1):
#     sum+=i;
# print(f"The sum of numbers upto {n} is:{sum}");


31.#Reverse a Number

# rev = 0;
# num = int(input("Enter a numer:"));
# while num>0:
#     rem = num % 10;
#     rev = rev * 10 + rem;
#     num//= 10;
# print(rev);


32.#Count digits in a number

# rev = 0;
# count = 0;
# num = int(input("Enter a numer:"));
# while num>0:
#     count+= 1;
#     num//= 10;
# print(count);


33.#Check whether a number is palindrome

# num = int(input("Enter a numer:"));
# temp = num;
# rev = 0;
# while num>0:
#     rem = num % 10;
#     rev = rev * 10 + rem;
#     num//= 10;
# if rev == temp:
#     print("palindrome");
# else:
#     print("Not palindrome");


34.#Find factorial using while loop

# n = int(input("Enter an Number:"));
# fact = 1;
# for i in range(1,n+1):
#     fact*= i;
# print(fact);


35.#Print multiplication table of a number

# n = int(input("Enter any number for multiplication table:"));
# e = int(input("Enter the end number:"));
# for i in range(1,e+1):
#     print(f"{i}x{n}={i*n}");


36.#Print vowels in a string

# string = input("Enter any String:").lower();
# for i in string:
#     if i in 'aeiou':
#         print(i);


37.#Count vowels and consonants in a string

# consCount = 0;
# vowelCount = 0;
# string = input("Enter any String:").lower();
# for i in string:
#     if i in 'aeiou':
#         vowelCount += 1;
#     else:
#         consCount += 1;
# print(f"consCount:{consCount}");
# print(f"vowelCount:{vowelCount}");


38.#Find sum of digits of a number

# rev = 0;
# total = 0;
# num = int(input("Enter a numer:"));
# while num>0:
#     total += num%10;
#     num//= 10;
# print(total);


39.#Find factorial using for loop

# n = int(input("Enter any number:"));
# fact = 1;
# for i in range(1,n+1):
#     fact *= i;
# print(fact);


40.#Print right triangle star pattern

# rows = int(input("Enter the number of rows:"));
# for i in range(1,rows+1):
#     print(i*"*");


41.#Print inverted star pattern

# rows = int(input("Enter the number of rows:"));
# for i in range(rows,0,-1):
#     print(i*"*");


42.#Print number pattern

# rows = int(input("Enter the number of rows:"));
# for i in range(1,rows+1):
#     for j in range(1,i+1):
#         print(j, end=" ");
#     print()


43.#Print number pattern

# rows = int(input("Enter an Number:"));
# num = 1;
# for i in range (1, rows+1):
#     for j in range(i):
#         print(num,end=" ");
#         num += 1;
#     print();


44.#Print pyramid star pattern

# rows = int(input("Enter an Number:"));
# for i in range(1,rows+1):
#     print(" "*(rows-i)+"*"*(2*i-1));

# ===================================== STRINGS ========================

45.#Find length of a string

# string = input("Enter any string:");
# print(len(string));


46.#Convert string to uppercase and lowercase

# upper = input("Enter any uppercase words:");
# lower = input("Enter any lowercase words:");
# print(upper.lower());
# print(lower.upper());



47.#Reverse a string

# string = input("Enter any string:");
# print(string[::-1]);


48.#Check whether a string is palindrome

# string = input("Enter any string:").lower();
# if string == string[::-1]:
#     print("Palindrome");
# else:
#     print("Not Palindrome");


49.#Count number of characters in a string

# count = 0;
# for i in string:
#     count += 1;
# print(count);


50.#Print first and last character of a string

# string = input("Enter any string:").lower();
# print(string[0]);
# print(string[-1]);


51.#Slice first half of a string

# string = input("Enter any string:");
# sliced = string[:len(string)//2];
# print(sliced);
# s = slice(0, len(string)//2);
# print(string[s]);


52.#Print alternate characters of a string

# string = input("Enter any string:");
# print(string[::3]);


53.#Remove first and last character of a string

# string = input("Enter any string:");
# print(string[1:-1]);

54.#Count occurrence of a character in a string

# count = 0;
# string = input("Enter any string:").lower();
# char = input("Enter any character:").lower();
# for i in string:
#     if char == i:
#         count += 1;
# print(count);



55.#Replace a word in a string

# string = input("Enter any string:");
# word = input("Enter the word to replace:");
# rep = input("Enter the word to get replace:");
# result = string.replace(rep,word);
# print(result);


56.#Check whether a string starts with a vowel

# string = input("Enter any string:").lower();
# if string[0] in 'aeiou':
#     print("The String Starts with Vowel");
# else:
#     print("The String didn't Starts with Vowel");



57.#Remove spaces from a string

# string = input("Enter any string:");
# print(string.replace(" ",""));



58.#Find number of words in a sentence

# string = input("Enter an sentence:");
# print(len(string.split()));

59.#Display formatted student marks

# name = input("Enter your Name:");
# sub1 = int(input("Enter the sub1 mark:"));
# sub2 = int(input("Enter the sub2 mark:"));
# sub3 = int(input("Enter the sub3 mark:"));
# print(f"Name:{name}");
# print(f"Mark1:{sub1}");
# print(f"Mark2:{sub2}");
# print(f"Mark3:{sub3}");
# print(f"Total:{sub1+sub2+sub3}");
# print(f"Average:{(sub1+sub2+sub3)//3}");


60.#Display formatted bill receipt

# item1 = input("Enter your item1 name:");
# item2 = input("Enter your item2 name:");
# item3 = input("Enter your item3 name:");
# prod1 = int(input("Enter the prod1 price:"));
# prod2 = int(input("Enter the prod2 price:"));
# prod3 = int(input("Enter the prod3 price:"));
# print(f"Prod1:{prod1}");
# print(f"Prod2:{prod2}");
# print(f"Prod3:{prod3}");
# print(f"Total:{prod1+prod2+prod3}");



61.#Display formatted employee salary slip

# emp_id = input("Emter the Employee id:");
# name = input("Enter the Employee name:");
# basic = float(input("Enter the basic salary:"));
# hra = basic * 0.10;
# da = basic * 0.20;
# pf = basic * 0.10;
# gross_salary = basic+hra+da;
# net_salary = gross_salary - pf;
# print("="*40);
# print(f"Name       :{name}");
# print(f"Employee_id:{emp_id}");
# print("="*40);
# print(f"Basic Salary:{basic}");
# print(f"HRA(10%)    :{hra}");
# print(f"DA(20%)     :{da}");
# print(f"PF(10%)     :{pf}");
# print(""*40);
# print(f"GROSS SALARY:{gross_salary}");
# print(f"NET SALARY:{net_salary}");
# print("="*40);


# ====================================================== FUNCTIONS =========================================

62.#Create a function to print your name

# def Name():
#     print("Nishwa");
# Name();


63.#Create a function to add two numbers

# def sum(a,b):
#     print(a+b);
# sum(3,4);


64.#Create a function to find square and cube of a number

# import math;
# def squarecube(num):
#     print(f"Square:{(int)(math.pow(num,2))}");
#     print(f"Cube:{(int)(math.pow(num,3))}");
# squarecube(5);


65.#Create a function to find factorial of a number

# def factorial(num):
#     fact = 1;
#     for i in range(1,num+1):
#         fact *= i;
#     print(fact);
# factorial(5);


66.#Create a function to check even or odd

# def evenOdd(num):
#     if num % 2 == 0:
#         print("It is Even");
#     else:
#         print("It is Odd");
# evenOdd(8);


67.#Create a function to find maximum of two numbers

# def maxMinTwo(a,b):
#     print("Maximum:",max(a,b));
#     print("Minimum:",min(a,b));
# maxMinTwo(2,4);



68.#Create a function to find minimum of three numbers

# def maxMinThree(a,b,c):
#     print("Maximum:",max(a,b,c));
#     print("Minimum:",min(a,b,c));
# maxMinThree(2,4,5);



69.#Create a function to check whether a number is prime

# def isPrime(num):
#     if num <= 1:
#         return False;
#     else:
#         for i in range(2, (int)(num**0.5)+1):
#             if num % i == 0:
#                 return False;
#     return True;

# num = int(input("Enter an number:"));
# if(isPrime(num)):
#     print("prime");
# else:
#     print("Not prime");



70.#Create a function to reverse a number

# def reverse(num):
#     rev = 0;
#     while num >0:
#         rev = rev * 10 + (num % 10);
#         num //= 10;
#     print(rev);
# reverse(123);


71.#Create a function to count vowels in a string

# def vowCount(input):
#     count = 0;
#     for i in input:
#         if i in 'aeiou':
#             count += 1;
#     print(count);
# vowCount("This is python");



72.#Create a function that returns sum of digits

# def Sum(a,b):
#     return a+b;
# print(Sum(10,29));



73.#Create a function that returns factorial

# def factorial(num):
#     fact = 1;
#     for i in range(1,num):
#         fact *= i;
#     return fact;

# print(factorial(5));


74.#Create a function that returns reversed string

# def reverseString(input):
#     return input[::-1];
# print(reverseString("Nishwa"));    


75.#Create a function using default arguments

# def hello(name = "Nishwa"):
#     print(f"Hello {name}");
# hello("Naveen");
# hello();



76.#Create a function to calculate simple interest using default rate

# def simpleinterest(p = 1000,t = 2,r = 5):
#     return (p*t*r) // 100;
# p = float(input("Enter the principle amount:"));
# t = int(input("Enter the time in years:"));
# r = float(input("Enter the interest rate(%):"));
# print(simpleinterest(p,t,r));
# print(simpleinterest());



77.#Create a function using keyword arguments to display student details

# def student(name, grade, sec, gender):
#     print(f"Name:{name}");
#     print(f"Grade:{grade}");
#     print(f"Section:{sec}");
#     print(f"Gender:{gender}");

# student(name = "Nishwa", grade = "3rd", sec = "C", gender = "Male");


78.#Create a function using *args to add multiple numbers

# def Sum(*args):
#     sum = 0;
#     for i in args:
#         sum += i;
#     print(sum);
# Sum(10,29,30);



79.#Create a function using *args to find maximum number

# def Sum(*args):
#     print(max(args));
# Sum(10,29,30);


80.#Create a function using **kwargs to display student information

# def Student(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")
# Student(Name = "Nishwa", Age = 23, Place = "Tnj");


# ============================================== ITERABLES ===================================

81.#Temperature monitor

# def tempDays(list):
#   count = 0;
#   for i in list:
#     if i > 35:
#         count += 1;
#   return count;     
# temps = [34, 36, 38, 33, 37, 35, 39];
# print(f"There are {tempDays(temps)} days above 35deg C");


82.#Character Frequency

# def vowels(name):
#     count = 0;
#     for i in name:
#         if i in 'aeiou':
#             count += 1;
#     return count;
# text = "Programming"
# print(f"There are {vowels(text)} vowels in the Text");


83.#Order Status Checker

# def orderCheck(orders):
#  for i in orders:
#   if i != "delivered":
#    return False;
#  return True;
# orders = ["delivered", "delivered", "delivered", "delivered"]
# if orderCheck(orders):
#  print("All orders are Delivered");
# else:
#  print("All orders not Delivered");


84.#Salary Validator

# def validSalary(salary):
#     total = 0;
#     for i in salary:
#         if i > 0:
#             total += i;
#     return total;
# salaries = [25000, -3000, 40000, 0, 15000];
# print(validSalary(salaries));


85.#Salary Validator

# def longestWord(sent):
#     words = sent.split();
#     longest = "";
#     for word in words:
#      if len(word) > len(longest):
#         longest = word;
#     return longest;
# sentence = "Iterables are very important in programming";
# print(longestWord(sentence));



86.#Login Failure Tracker

# def failures(list):
#     count = 0;
#     max_count = 0;
#     for i in list:
#         if (not i):
#             count += 1;
#             if count > max_count:
#                max_count = count;
#         else:
#             count = 0;
#     return max_count;
# attempts = [True, False, False, True, False, False, False,True];
# print(failures(attempts));


87.#Sensor Data 

# def maxNum(data):
#     numbers = [number for number in data if isinstance(number,int)];
#     return max(numbers);
# data = [23, "error", 45, None, 67, "N","A", 12];
# print(maxNum(data));


88.#Character Run Counter 

# def characterRun(text):
#     if not text:
#         return 0,None;
#     current_char = text[0];
#     current_count = 1;
#     max_char = text[0];
#     max_count = 1;
#     for char in text[1:]:
#         if char == current_char:
#             current_count += 1;
#         else:
#             current_char = char;
#             current_count = 1;      
#         if max_count < current_count:
#             max_count = current_count;
#             max_char = current_char;
#     return max_char, max_count;
# text = "aaabbccccdaaeeeee";
# char ,count = characterRun(text);
# print(f"{char},{count}"); 


89.#Character Run Counter

# stops = [10, -2, 5, -3, 7, -8, 4]
# def busStops(stops):
#     max_passenger = 0;
#     current_passenger = 0;
#     for people in stops:
#         current_passenger += people;
#         max_passenger = max(max_passenger, current_passenger);
#     return max_passenger;
# print(busStops(stops));



90.#Unique Element Detector

# items = [1, 2, 2, 3, 4, 3, 5];
# def uniqueElement(items):
#     freq = {};
#     for item in items:
#         if item in freq:
#             freq[item] += 1;
#         else:
#             freq[item] = 1;
#     result = [];
#     for value in freq:
#         if freq[value] == 1:
#             result.append(value)
#     return result;
# print(uniqueElement(items));


# def reverse(a):
#     return a[::-1];
# a = [1,2,3,4,5];
# print(reverse(a));


# def camelCase(s):
#     count = 0
#     for ch in s:
#         if ch.isupper():
#             count += 1
#     return count
# string = "waTerBottlE"
# print(camelCase(string))


# def leftrotate(s):
#     k = 2
#     k = k%len(s);
#     return (s[k:] + s[:k])

# s = [1,4,23,4,6,3,6,2,56];
# print(leftrotate(s));    


#📦 DATA STRUCTURES IN PYTHON
#1️⃣ LISTS
#📝 Practice Programs

# 1.Create a list of 5 numbers and print the sum

# list = [1,2,3,4,5];
# sum = 0;
# for i in list:
#     sum += i
# print(sum);    

# Find the largest & smallest number in a list


# list = [1,2,3,4,5];
# sum = 0;
# Max= max(list);
# print(Max);

# Reverse a list without using reverse()

# list = [1,2,6,7,3,4,5];
# # list.sort(reverse = True);
# print(list.sort(reverse = True));

# Count how many even numbers are in a list

# numbers = [1,2,3,4,5,6,7];
# print(len(numbers));

# Remove duplicates from a list

# numbers = [1,1,2,2,3,3,4,5,6,7,8,9,10]
# unique = []
# for i in numbers:
#     if i not in unique:
#         unique.append(i);
# print(unique);       

# numbers = (1,2,3,4,5,6,"Nishwa")
# lst = list(numbers)
# # print(type (lst))
# print(lst)
# lst.append("Naveen")
# print(lst)

# numbers = (1,2,3,4,5,6)
# print(max(numbers));

# a,b = (10,20)
# b,a = (a,b)
# print(a,b)

# num1 = {1,2,3,4,5}
# num2 = {6,7,8,9,10}
# num3 = {5,6,7,4,6}
# print(num1 | num2)
# print(num1 & num3)
# print(num1 - num2)

#====================================================== DICTIONARY =========================

# Student = {
#     "Name":"Nishwa",
#     "Age":23,
#     "Place":"Tnj"
# }
# # print(Student["Name"]);
# for value in Student.keys():
#     print(value)

#========================================================== SET ============================

# nums = [1,2,3,4,5,6,2,3,4]
# rem = set(nums)
# print(rem)
# 
# 
# 1️⃣ Remove the last even number using pop()

# lst = [1,2,3,4,5,6,7,8]
# lst.pop()
# print(lst)

#2️⃣ Remove all occurrences of a value using remove()

# lst = [1,2,2,2,3,4,4,5,6,7,8]
# val = 2
# while val in lst:
#     lst.remove(val)
# print(lst)    

# lst = [1,2,3,4,5,6,7,8,9,10]
# lst.append(10);
# lst.pop(0)
# lst.remove(2)
# print(lst)
#================================================================
# lst = []
# lst.append(10)
# lst.append(20)
# lst.append(30)
# lst.append(40)
# print(lst)

# topElement = lst.pop()
# print(f"Top Element:{topElement}")

# print(lst)

# print(len(lst) == 0)
#============================================================================
#4️⃣ Delete an element only if it exists (no error)

# lst = [1,2,3,4,5,6,7,8,9,10]

# val = 3
# if val in lst:
#     lst.remove(val)
# print(lst)    

#===================================================================================

# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")
#     print()    

#=================================================================

# for i in range(5):
#     for j in range(i):
#         print("*",end=" ")
#     print()    

#=====================================================================

# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

#====================================================================

# for i in range(1,5):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()    

#======================================================================

# n = 5
# for i in range(1,n+1):
#     print(" "*(n-i) + "*  "*i)

#====================================================================

# lst = [1,2,3,4,5,6,7,8,9,10]
# even_lst = [i for i in lst if i%2 == 0]
# print(even_lst)

# import random
# print(random.randint(1,5))

#==========================================

# import random
# is_running =True
# random_num = random.randint(1,10)
# while is_running:
#    num = int(input("guess any Number(1-10):"))
#    if num == random_num:
#       print("You Won")
#       is_running = False

#================================================================ 

# import random

# cards = ["A", "K", "Q", "J"]
# random.shuffle(cards)

# print("Shuffled cards:", cards)


# import random
# lotery  = random.sample(range(10),10)
# print(lotery)

# def display(**info):
#     print(info)
# display(name="Nishwa", age=23, place="Tnj")    

# square = lambda x: x*x
# print(square(5))


#============================================================ TIMER PROGRAM ==============================================
# import time

# hrs = int(input("Enter Hours:"))
# mins = int(input("Enter Minutes:"))
# secs = int(input("Enter Seconds:"))

# total_secs = (hrs * 3600 + mins * 60 + secs) * 1000

# for hr in range(total_secs, 0, -10):
#     hour = hr// (3600*1000)
#     minutes = (hr % (3600*1000)) // (60*1000)
#     seconds = (hr % (60*1000)) // 1000
#     milli = hr%1000

#     print(f"{hour:02d}:{minutes:02d}:{seconds:02d}:{milli:03d}" , end="\r")
#     time.sleep(0.01)

# ========================================================  SHOPPING CART ==========================================================

# cart = {}
# total = 0 
# is_running = True
# while is_running:
#     item = input("Enter the item (or done to exit):")
#     if item.lower() == "done":
#         break

#     price = int(input("Enter the price:"))
#     quant = int(input("Enter the quantity:"))
#     cart[item] = price * quant
#     total += price*quant
    
# disc = int(input("Enter the discount amount:"))
# disc_amount = (disc / 100) * total
# amount_after_disc = total - disc_amount

# tax = float(input("Enter the tax amount:"))
# tax_amt = (tax / 100) * amount_after_disc
# final_amt = amount_after_disc + tax_amt

# for item , val in cart.items():
#     print(f"{item} = {val}")
# print(final_amt)        

#============================ question answer ===================

# quiz = [
#     ["What is the capital of France?", "A. London", "B. Paris", "C. Rome", "D. Berlin", "B"],
#     ["Which planet is known as Red Planet?", "A. Earth", "B. Mars", "C. Jupiter", "D. Venus", "B"],
#     ["2 + 5 = ?", "A. 5", "B. 6", "C. 7", "D. 8", "C"]
# ]

# score = 0

# for question in quiz:
#     print("\n"+question[0])
#     for option in question[1:5]:
#         print(option)

#     answer = input("Enter your answer(A/B/C/D):").upper()
#     if answer == question[5]:
#         print("Correct Answer!!")
#         score += 1
#     else:
#         print("Wrong Answer")

# print(f"Your Final Score is {score} / {len(quiz)}")                   

#=======================================    menu ==============================

# menu = {
#     "popcorn":120,
#     "pizza":140,
#     "chips":100
# }
# cart = {}
# total = 0
# is_running = True
# for item,value in menu.items():
#         print(f"{item}:₹{value}")

# while is_running:
#         item = input("Enter the item Picked (done to quit):")
#         if item.lower() == "done":
#                 break
#         quan = int(input("Enter the Quantity:"))

#         if item in menu:
#                 cart[item] = quan
#                 total += menu[item] * quan
# print("===============Bil===============")                
# print("="*30)
# for key,value in cart.items():
#         print(f"{key} : {value}==> x {cart[key]} = {cart[key] * menu[key]}")
# print(f"Total:{total}")

#================================== Number guessing game ======================
# import random

# number = random.randint(1,10)
# guess = 0

# while guess != number:
#     guess = int(input("Guess Number Between 1 - 10:"))
    
#     if guess < number:
#         print("Too Low")
#     elif guess > number:
#         print("Too High")
#     else:
#         print("Congratulations You Win!!")        

#========================================  RPS GAME ==================================

# import random

# choices = ["rock", "paper", "scissor"]
# computer = random.choice(choices)
# user = input("Enter (rock/paper/scissor):").lower()

# print(f"computer:{computer}")

# if user == computer:
#     print("Tie")
# elif (user == "rock" and computer == "scissor") or (user == "scissor" and computer == "paper") or (user == "paper" and computer == "rock"):
#     print("You win!!")
# else:
#     print("You Loss!!")       

# import math

# x = 4.7

# print("Ceil value:", math.ceil(x))
# print("Floor value:", math.floor(x))

# from datetime import datetime

# now = datetime.now()
# print(now)

# birth = datetime(2006,6,30)
# now = datetime.now()
# age = now.year - birth.year
# print(age)

# now = datetime.now()
# print(f"Date:{now.strftime("%d-%m-%y")}")
# print(f"Date:{now.strftime("%H-%M-%S")}")


# print("Current Directory:", os.getcwd())
# import os

# os.mkdir("C:/Users/nishw/Nishwa.py")
# print("Folder Created")import os

# print(os.listdir())

# import sys
# print(sys.version)

# code = sys.argv
# print(code)

# num = int(input("Enter a number: "))

# if num < 0:
#     sys.exit("Negative number entered!")

# print("Valid number")


# ================================ INHERITANCE ================================
# class Student:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print(f"Name:{self.name}")
#         print(f"Age:{self.age}")

# class person(Student):

#     def __init__(self,name,age, place):
#         super().__init__(name, age)
#         self.place = place 

#     def show(self):
#         print(f"Place:{self.place}")

# s1 = person("Nishwa", 21, "Tnj")
# s1.display()        
# s1.show()        


# class Student:

#     def display(self):
#         print("This is Student")

# class person:

#     def show(self):
#         print("This is Person")

# class New(Student,person):

#     def get(self):
#         print("This is new")

# n1 = New()
# n1.display()
# n1.show()    
# n1.get()


# class Grandfather:

#     def gf(self):
#         print("This is Grandfather")

# class Father(Grandfather):

#     def fr(self):
#         print("This is Father")

# class Child(Father):

#     def cld(self):
#         print("This is Child") 

# a1 = Child()
# a1.cld()
# a1.fr()
# a1.gf()

# class Parent:

#     def par(self):
#         print("This is Parent")

# class child1(Parent):

#     def ch1(self):
#         print("Child1 bike") 

# class child2(Parent):

#     def ch2(self):
#         print("Child2 bike")   

# d1 = child1()
# d2 = child2()

# d1.par()
# d1.ch1()

# d2.par()
# d2.ch2()

# ============================ METHOD OVERRIDING ===============================

# class Animal:

#     def sound(self):
#         print("Sounds")
# class Dog(Animal):

#     def sound(self):
#         print("Barks")
# class Cat(Animal):    

#     def sound(self):
#         print("Meow")

# D = Dog()
# C = Cat()

# D.sound()
# C.sound()


#===================================================================================

# class Student:

#     @staticmethod
#     def iseligible(age):
#         if age > 18:
#             return "Eligible"
#         else:
#             return "Not Eligible"
        
# s = Student.iseligible(10)
# print(s)        

#===========================================================================

# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     @classmethod
#     def class_method(cls,data):
#         name, age = data.split(",")
#         return cls(name, int(age))

# s1 = Student("Nishwa", 20)
# s2 = Student.class_method("Naveen,30")

# print(s2.name, s2.age)