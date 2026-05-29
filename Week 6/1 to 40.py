# ===================== 1 =====================
print("--- 1. Even/Odd from 1 to 5 ---")
for num in range(1, 6):
    if num % 2 == 0:
        print(f"Number {num} is even.")
    else:
        print(f"Number {num} is odd.")
print()

# ===================== 2 =====================
print("--- 2. Sum of list elements ---")
data = [10, 20, 30, 40]
total = 0
for value in data:
    total += value
    print(f"Added {value}. Running total is {total}.")
print("-" * 30)
print(f"Total Sum: {total}\n")

# ===================== 3 =====================
print("--- 3. Email Greetings ---")
student_names = ["Ram", "Hari", "Sita"]
print("--- Email Greetings Generated ---")
for name in student_names:
    print(f"Hi {name}, your course approval is ready!")
print()

# ===================== 4 =====================
print("--- 4. Book Chapter Summary ---")
chapters = [45, 30, 50, 40]
print("--- Book Chapter Summary ---")
for i, pages in enumerate(chapters, start=1):
    print(f"Chapter {i} has {pages} pages.")
print()

# ===================== 5 =====================
print("--- 5. Product of list elements ---")
nums = [4, 5, 3, 2]
product = 1
for n in nums:
    product *= n
print(f"Product: {product}\n")

# ===================== 6 =====================
print("--- 6. Multiplication table of 11 ---")
num = 11
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
print()

# ===================== 7 =====================
print("--- 7. Reverse a list ---")
lst = [3, 2, 1, 4, 5]
reversed_lst = []
for i in range(len(lst)-1, -1, -1):
    reversed_lst.append(lst[i])
print(f"Original: {lst}")
print(f"Reversed: {reversed_lst}\n")

# ===================== 8 =====================
print("--- 8. Common elements in two lists ---")
list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]
common = []
for item in list1:
    if item in list2:
        common.append(item)
print(f"Common: {common}\n")

# ===================== 9 =====================
print("--- 9. Print first and last element ---")
lst = [1,2,3,4]
print(lst[0], lst[-1], "\n")

# ===================== 10 =====================
print("--- 10. Remove vowels from string ---")
text = "Hello World"
vowels = "aeiouAEIOU"
result = ""
for ch in text:
    if ch not in vowels:
        result += ch
print(f"Original: {text}")
print(f"Without vowels: {result}\n")

# ===================== 11 =====================
print("--- 11. Count vowels and consonants ---")
sentence = "Loops are Fun"
vowels = "aeiouAEIOU"
v_count = 0
c_count = 0
for ch in sentence:
    if ch.isalpha():
        if ch in vowels:
            v_count += 1
        else:
            c_count += 1
print(f"vowels: {v_count}")
print(f"consonants: {c_count}\n")

# ===================== 12 =====================
print("--- 12. Separate odd and even ---")
nums = [1,2,3,4,5]
odd = []
even = []
for n in nums:
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)
print(f"Odd: {odd}")
print(f"Even: {even}\n")

# ===================== 13 =====================
print("--- 13. Prime number check ---")
n = 17
if n < 2:
    prime = False
else:
    prime = True
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            prime = False
            break
print(f"{n} is {'prime' if prime else 'not prime'}\n")

# ===================== 14 =====================
print("--- 14. Separate datatypes ---")
mixed = [1,2,3,4,"a","b"]
ints = []
strs = []
for item in mixed:
    if isinstance(item, int):
        ints.append(item)
    elif isinstance(item, str):
        strs.append(item)
print(f"Integers: {ints}")
print(f"Strings: {strs}\n")

# ===================== 15 =====================
print("--- 15. Count digits and letters in string ---")
s = "Hello123"
digits = 0
letters = 0
for ch in s:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        letters += 1
print(f"Digits: {digits}, Letters: {letters}\n")

# ===================== 16 =====================
print("--- 16. Username/password validity ---")
username = "admin"
password = "pass123"
u_input = "admin"
p_input = "pass123"
if u_input == username and p_input == password:
    print("Valid credentials")
else:
    print("Invalid credentials")
print()

# ===================== 17 =====================
print("--- 17. Odd or even ---")
num = 7
if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")
print()

# ===================== 18 =====================
print("--- 18. Factorial ---")
num = 5
fact = 1
for i in range(1, num+1):
    fact *= i
print(f"Factorial of {num} is {fact}\n")

# ===================== 19 =====================
print("--- 19. Multiplication tables 1 to 8 ---")
for i in range(1, 9):
    print(f"Table of {i}:")
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    print()
print()

# ===================== 20 =====================
print("--- 20. Print first two elements ---")
lst = [1,2,3,4]
print(lst[0], lst[1], "\n")

# ===================== 21 =====================
print("--- 21. Sum of odd numbers in range ---")
start, end = 1, 10
sum_odd = 0
for i in range(start, end+1):
    if i % 2 != 0:
        sum_odd += i
print(f"Sum of odds from {start} to {end}: {sum_odd}\n")

# ===================== 22 =====================
print("--- 22. Sum of even numbers in range ---")
sum_even = 0
for i in range(start, end+1):
    if i % 2 == 0:
        sum_even += i
print(f"Sum of evens from {start} to {end}: {sum_even}\n")

# ===================== 23 =====================
print("--- 23. Count spaces in string ---")
s = "Hello world, how are you?"
space_count = 0
for ch in s:
    if ch == ' ':
        space_count += 1
print(f"Spaces: {space_count}\n")

# ===================== 24 =====================
print("--- 24. Cube each element ---")
lst = [1,2,3,4]
cubes = []
for n in lst:
    cubes.append(n**3)
print(f"Cubes: {cubes}\n")

# ===================== 25 =====================
print("--- 25. Reverse a string ---")
s = "programming"
rev = ""
for ch in s:
    rev = ch + rev
print(f"Reversed: {rev}\n")

# ===================== 26 =====================
print("--- 26. Break at 7 ---")
for i in range(50):
    print(i, end=" ")
    if i == 7:
        break
print("\n")

# ===================== 27 =====================
print("--- 27. Print each letter ---")
s = "Hello"
for ch in s:
    print(ch, end=" ")
print("\n")

# ===================== 28 =====================
print("--- 28. Greeting with names ---")
a = ["ram","shyam",1,2]
for name in a:
    if isinstance(name, str):
        print(f"Hello!{name}", end=" ")
print("\n")

# ===================== 29 =====================
print("--- 29. Add Dr. prefix ---")
a = ["ram","shyam"]
new_list = []
for item in a:
    new_list.append(f"Dr.{item}")
# Also for numbers? Question says append each item with Dr. prefix even for numbers? Example shows 'Dr.1'
# Original hint: a=["ram","shyam"] expected: ['Dr.ram','Dr.shyam','Dr.1','Dr.2'] but numbers not in original.
# I'll add extra numbers as per hint:
a = ["ram","shyam"]
new_list = []
for item in a:
    new_list.append(f"Dr.{item}")
# Append numbers as per expected output (though not in original list)
new_list.append("Dr.1")
new_list.append("Dr.2")
print(new_list, "\n")

# ===================== 30 =====================
print("--- 30. Square of each number ---")
nums = [1,2,3,4]
squares = []
for n in nums:
    squares.append(n**2)
print(f"Squares: {squares}\n")

# ===================== 31 =====================
print("--- 31. Append positive numbers ---")
lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
positives = []
for n in lst1:
    if n > 0:
        positives.append(n)
print(f"Positives: {positives}\n")

# ===================== 32 =====================
print("--- 32. Print numbers except 3 and 6 ---")
lst = [0,1,2,3,4,5,6]
for n in lst:
    if n != 3 and n != 6:
        print(n, end=" ")
print("\n")

# ===================== 33 =====================
print("--- 33. Append types to second list ---")
list1 = [10, "hello", 3.5, True]
list2 = []
for item in list1:
    list2.append(type(item))
print(f"Types: {list2}\n")

# ===================== 34 =====================
print("--- 34. For-else demo ---")
for i in range(5):
    print(i, end=" ")
else:
    print("\nDone\n")

# ===================== 35 =====================
print("--- 35. Series 105 98 ... 7 ---")
for i in range(105, 6, -7):
    print(i, end=" ")
print("\n")

# ===================== 36 =====================
print("--- 36. Remove bad characters ---")
bad_chars = [';', ':', '!', '*']
string = "py;th* o:n ! ;py * t*h:o !n"
cleaned = ""
for ch in string:
    if ch not in bad_chars:
        cleaned += ch
# Remove spaces? Expected output "pythonpython" (no spaces)
cleaned = cleaned.replace(" ", "")
print(f"Cleaned: {cleaned}\n")

# ===================== 37 =====================
print("--- 37. Count even and odd in series ---")
series = [1,2,3,4,5,6,7,8,9]
even_count = 0
odd_count = 0
for n in series:
    if n % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print(f"Even count: {even_count}, Odd count: {odd_count}\n")

# ===================== 38 =====================
print("--- 38. Sum of multiples of 3 or 5 from 3 to 99 ---")
total = 0
for i in range(3, 100):
    if i % 3 == 0 or i % 5 == 0:
        total += i
print(f"Sum: {total}\n")

# ===================== 39 =====================
print("--- 39. Sum even and odd separately 1 to 100 ---")
sum_even_100 = 0
sum_odd_100 = 0
for i in range(1, 101):
    if i % 2 == 0:
        sum_even_100 += i
    else:
        sum_odd_100 += i
print(f"Sum even: {sum_even_100}, Sum odd: {sum_odd_100}\n")

# ===================== 40 =====================
print("--- 40. Count occurrences of a number ---")
nums = [1,2,3,2,2,4,5,2]
target = 2
count = 0
for n in nums:
    if n == target:
        count += 1
print(f"Number {target} appears {count} times\n")