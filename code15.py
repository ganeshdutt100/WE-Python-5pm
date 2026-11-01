# a  =  "Hello, World!"
# b  = '''Question4 . Fibonacci Series Generator
# Task: Print the first 10 numbers of the Fibonacci series (0, 1, 1, 2, 3, 5, 8...), where each number is the sum of the two preceding ones.
# 
# Question5 : Sum of Squares
# Task: Calculate the total sum of the squares of all numbers from 1 to 5 (i.e., 1^2 + 2^2 + 3^2 + 4^2 + 5^2).
# -------------------------------loop Basic Questions--------------- 
# Question1 The Even Number Jumper (Using Step)
# Task: Print all even numbers from 2 to 20 by using a "jump" or step value of 2 in the range() function.
# 
# Question2 The Countdown (Negative Step)
# Task: Print a reverse countdown from 10 down to 1.
# range(1 , 11 , -1) 
# 
# Question3 The Auto-Table (Multiplication)
# Task: Print the multiplication table for the number 3 using a loop.
# 
# Question4 The Piggy Bank (Basic Summation)
# Task: Add up all the numbers from 1 to 5 and print the final total.
# 
# 
# 
# Question-1 The Delivery App (Callback with Return)
# Task: Create a restaurant function that prepares food and then uses a delivery_boy callback to deliver it and return a final status.
# 
#  -------------------function-------------------------------------------------
# 
# The Secret Password (If-Else + Return)
# Task: Ek function check_password(word) banayein. Agar password ki lambaai (length) 8 characters se kam hai, toh False return kare, warna True return kare.
# 
# The Smart Multiplier (Default Parameter)
# Task: Ek function multiply(a, b) banayein. Agar user doosra number b dena bhool jaye, toh function apne aap usko 10 maan le aur multiply karke answer print kare.
# 
# The Average Scorer (List + Loop + Return)
# Task: Ek function get_average(marks) banayein jisme marks ki ek List pass ki jaye. Function sabhi marks ko jode, unka average nikale, aur answer return kare.
# 
# The RTO Officer (Multiple Parameters)
# Task: Ek function check_driving(age, has_license) banayein. Agar age 18 ya usse zyada hai AUR has_license True hai, tabhi "Can Drive" print kare. Kisi bhi ek cheez ke kam hone par "Cannot Drive" print kare.
# 
# The Dictionary Detective (Dict + If-Else)
# Task: Ek function banayein jisme city_temp naam ki dictionary (jaise {"Delhi": 40, "Mumbai": 35}) aur ek shahar ka naam pass kiya jaye. Agar shahar dictionary mein hai toh uska temperature bataye, nahi toh "City not found" bole.
# 
# The Text Decoder (String + Loop)
# Task: Ek function remove_vowels(word) banayein. Yeh word ko check kare aur saare vowels (a, e, i, o, u) ko hatakar (ya '*' lagakar) naya word return kare.
# 
# The Emoji Adder (List Updating)
# Task: Ek function jisme ek list of messages pass karein. Function For Loop lagakar har message ke end mein "😊" add kare aur nayi list wapas bheje.
# 
# The VIP Discount (Return vs Print)
# Task: Ek function calculate_discount(bill) banayein. Agar bill 1000 rupaye se zyada hai, toh 10% discount kaat kar final amount return kare. Agar kam hai, toh poora amount return kare.
# 
# Find the Topper (Dict + Loop)
# Task: Ek function find_topper(students) banayein jisme bacchon ke naam aur marks ki Dictionary di jaye. Function loop chala kar check kare ki sabse zyada marks kiske hain aur uska naam print kare.
# 
# The Even Number Collector (List Filter)
# Task: Ek function banayein jisme ek numbers ki List daali jaye. Function ek nayi khali list banaye, usme se sirf Even (Sam) numbers nikal kar dale, aur us nayi list ko return kare.
# 
# Hard Level: The Boss Stage (5 Questions)
# Yeh questions thode tricky hain jisme Callbacks, Nested logic, aur multi-step problem solving ki zaroorat padegi.'''
# 
# c =  'hello Python '
# print(a, b, c)

# a  =  " hello Python "
# email  =  "john.doe@example.com"
# output  =  email.strip()
# print(len(output))
# print(email.split("@"))
 
# print(a.split())
# output  =  a.strip()
# print(len(output))
# print(a[-1])
# print(a[5:])
# print(a[:12])
# print(a[0:12:2])
# print(a[::-1])

# print(len(a))
# print(a.upper())
# print(a.lower())
# print(a.replace("o", "a"))


# a  =  "Hello"
# b  =  "World"
# print(a + " " + b)
# print(f"{a} {b}")
# name  =  "Ganesh Dutt"
# role =  "Full Stack Developer"

# print(f"Hello, my name is {name} and I am a {role}.")

# a  =  "Hello\tWorld!"
# print(a)  # Output: World
# value  =  "C:\\Users\\ganes\\OneDrive\\Desktop\\Classes\\WE_Python_5pm"
# print(value)




# def fun(email):
    # clean_data  = email.strip().lower()  # Remove leading and trailing whitespace and convert to lowercase
    # return f"Email: {clean_data}!"

# print(fun("  P@example.com  "))  # Output: Email: p@example.com


# "GaneshDutt"

# def password(passValue):
#     length   =  len(passValue)
#     output  = "*"*length
#     return output
# 
# 
# print(password("GaneshDutt"))  # Output: GaneshDutt

def find_largest_word(sentence):
    words  = sentence.split()
    largest = words[0]
    for word  in words:
        if len(word) > len(largest):
            largest = word

    return largest        
    # return(largest)
print(find_largest_word("Ganesh Dutt is a Full Stack Developer"))  

 password  = "Ganesh@123456"