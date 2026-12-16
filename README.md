# pes_3p1

this repo is created for the 5 days of training for 3rd sem students of PES Mandya. It was held in 1st week of Nov 2026. The content was Git and commands, Core Python concepts, problem solving on loops, recursion, arrays and strings. They also learnt basic DSA

---

## BLC PYTHON TRAINING FOR 3RD SEM E&C PES MANDYA

Programming Language Concepts
Core Python Concepts (Pythonic)
Some of the Libraries (str, list, tuple, dict, set, date)
Problem Solving (BLC Caliber, Coding practice)
Basic DSA (Searching and Sorting and Stack and Queue)

## App Installations:

    notepad_pp 	(To make Quick Notes)
    vs_code 	(To make Documentations and Coding and Development)
    python
    node 		(For Java Script and ReactJS)
    git
    git_desktop
    mongo_db 	(server, compass, shell)

## Git Commands:

Create git account (Use your permanent email and ph number)
Login to your git account
Create new Repository (Repo)
Name: blc_3p1_nov26 (student repo name)
pes_3p1_nov26 (Trainer repo name)
Give description for the new Repo
Keep the Repo public so that the trainer can access it
Add readme.md file to add notes
Keep other settings in tact.
Git configuration:

> git config --global user.name "your_git_username"

> git config --global user.email "your@email.com"

### Steps to create Git Personal Access Token (PAT):

    Click profile picture (Top right corner)
    Next page, scroll down click developer settings
    Next page click Personal access tokens and select classic
    Next page click generate new token and select classic
    Next page, give note, select no-expiry, select Repo checkBox
    Copy the PAT and mail it to your self with git_pat/git pat

> git clone https://github.com/neelmyna/pes_3p1

> git clone https://PAT@github.com/neelmyna/pes_3p1

## Git Push Operation:

> git add <path>
> This command lists/stages all the files that need to be updated in the remote repo

> git commit
> This command creates an object, stores/copies content of all the files that are staged and then the object is encrypted.

> git push

## This command finally uploads the commited object to the server.

## HOW DATA IS STORED IN MEMORY

The smallest unit of memory is BIT
In one bit we can stored 0 or 1

We ca make patterns of 0s and 1s and assume them to be some data

Let
000 000 be A
000 001 be B
000 011 be C etc.

Different group of people can have their own patterns.
But if we have to work on very big project like Airbus.....

ASCII
256 characters
ASCII Value ASCII Char BINARY
65 A 0100 0001
66 B
90 Z
97 a
99 c
122 z

ASCII value starts from 0 and 255

Let us take 45
0010 1101

Let us now store -45
absolute(-45)
45
0010 1101
1101 0010
1
1101 0011
= -1*2(7) + 1*2(6) + 1\*2(4) + 3
= -128 + 64 + 16 + 3
= -64 + 19
= -45

DTs in Python:
int
float
str
chr

Everything in Python is an Object

In C/C++/Java:
int num = 55;
int age = age;
int studentAge = 17;

class VtuStudentAge
int minimumAge = 18
int studentAge = 0
int maximumAge = 60

class BankAccount
int accNumber
string name
float balance
string type
int phoneNumber

    create()
    update()
    delete()
    freeze()
    search()
    list()

---

# Operators

## Arithmetic Operators

- - - - % \*\* / //

result = x - y ** z ** n // t

- All are binary operators (We need minimum 2 operands)
- I/P are numbers
- O/P is number
- We use Infix notation to code the arithmetic expressions
- But the infix expressions are converted to post-fix and only then they are evaluated. This is beceuse the priority/precedence of operators are different.
- All Arithmetic operators are evaluated from left to right. But this property is over-ridden by priority of operators.
- All operators except \*\* has left to right associtivity.

```
x + y
5 + 7

0101
0111
1100

m + n
5 + 4.33
```

- When ever we have int + float in the expression, the int is implicitly converted to float and then the expression is evaluated.

## Relational Operators

> < >= <= != ==

num
n is 10 or 20
for(i = 1; i < n+1; i++)
for(i = 1; i <= n; i++)
print(num * i = (num*i))

5 _ 2 = 10
5 _ 3 = 15
5 \* 4 = 20

(2, 45)
x > 2 and x < 45

[5, 50]
x >= 5 and x <= 50

(50, 100]
x > 50 and x <= 100

---

5. Check if a number is Perfect Square
6. There are 2 relational operators using which we can implement the other 4. Which are they? And show the implemention.

---

Day3 Topics:
result problem _
math table problem for O/P formatting _
restaurant problem _
range function implementation _
functions in Python
command line args \*

DAY4 TOPICS:
Default Args, Named Args, Return type in functions
list class, methods and comprehension and problems
string class, methods, slicing and problems
Core Python functions

---

## Tech Stack you can learn:

1. Data Science (Data Analytics, Data Visualization and AI Tools)
2. AI (GenAi, AgenticAI, RAG, LLMs, SLMs and others)
3. Cloud Computing and DevOps (Git, GitLab, Dockers, Kubernates, Jenkins, CI/CD, MicroServices, AWS)
4. Cyber Security and Networking
5. Embedded Programming
6. Core Programming using Java/Modern C++
7. Mobile and or Web App Devlopment (FrontEnd, BackEnd, Database)

---

## range function in Python

It takes a range of values and works on Right-Open basis.

range(n) [0, n-1] with increment of 1 (default)
range(m, n) [m, n-1] with default increment
range(m, n , i) [m, n-1] with increment of i
range(n, m, -i) [n, m+1, -i] with decrement of i
Consider m < n in all cases.

def my_function():
print('hello world')

def my_function(arg):
print(arg)

## Core Python Functions

len(), max(), min(), sum()
sorted()

---

i += 1
j -= 1
a[i] = b[j]
b[j] -= 1

i++
j--
a[i] = b[j]
b[j]--

a[++i] = b[--j]-- // Highly Low Cohesive Code
sum = x++ - --y

---

import math

Read N 7
Read P 3

Read N prices
prices []
prices = [-3, -4, 5, 1, 8, -20, -30]

sort prices
prices = [-30, -20, -4, -3, 1, 5, 8]

sum = 0
for i in range(p):
sum = sum + math.abs(array[i])
print sum

public class Demo extends Object {
public static voiud main(String args[]) {
Scanner scanner = new Scanner(System.in);
System.out.print("Enter number of shoes: ");
int n = scanner.nextInt():
System.out.print("Enter number of shoes Shreya and Mom can carry: ");
int p = scanner.nextInt():
System.out.println("Enter prices of " + n + " shoes");
int array[] = new int[n];
for(int i = 0; i < n; i++)
array[i] = scanner.nextInt();
Arrays.sort(array);
int sum = 0;
for(int i = 0; i < p; i++)
if(array[i] < 0)
sum = sum + array[i];
System.out.println(sum);
}
}

---

## PROBLEM SOLVING:

1. \*Understand the problem and be assured that you have no ambiguity. Remove/Isolate the unwanted information. Thus you end up getting the data/input. And the relevant information.

2. \*Find the solution to the problem using a tested and proven technique or using trial and error method or may be by applying some mathematical formula.
3. Write the algorithm
   Each step in the algorithm must SIMPLE, finite and unambigious.
4. \*Pscuecode
5. Verfy the solution. Flow chart or Data Flow Diagram.
   Check for Cyclomatic Complexity.
6. \*Code it!
7. Unit testing (white box testing)
8. Optimization
9. Documentation

---

# Searching & Sorting Algorithms:

Linear Search
Binary Search
Bubble Sort
Insertion Sort
Quick Sort

# Steps to Study an Algorithm:

1. How the algorithm works. Watch the simulation of the algorithm.
2. Write the Algorithm (step by step procedure) and Pseudocode
3. Code it!
4. Find the efficiencies (BCE, WCE)
5. Optimize
6. Compare the algorithms
7. Applications

# Linear Seacrh

Size of I/P data is N elements
Best case scenario: 1st element is the search element
So, number of searches is 1
Big-Oh Notation
BCE of Linear Search is O(1)
Worst case scenario:
When the search element is not found
Search element is found at last position
In both the cases number of searches is N
Thus WCE of Linear Search is O(N)

### Big-Oh Properties:

1. It is used to find WCE of an algorithm. However we can find the other two as well.
2. It considers N to be very big
3. It does not give you the exact efficiency of the algorithm. Rather its duty is to give the ORDER in which the algorithm is.

In Linear search, The average case scenario is that the element is found at mid of the data structure (Array). Thus the number of searches may be ~ N/2.
So ACE of Linear search is O(N)

### Assigment:

Implement find() and index() methods of str class.
s = 'mandya karnataka'
s.find('taka')
s.find('mandya', 5)
s.find('nataka', 2, 15)

---

## Binary Search

I/P size is N

Let Number of iterations be X

N N/2 N/4 N/8 ............ 8 4 2 1
2(2) 2(1) 2(0)
N = 2(X-1)
2 pow X = N
X = LogN

---

# PHASE 2

Day1 14-12-2026 MONDAY

M
N
M > N
M number of numbers is being transported from Mysuru to Mandya.
Only N number of numbers are delivered in Mandya.
Print the Missing numbers. If a number is missing more than once, print it once.

Read M
Read M numbers ORIGINAL_LIST
Read N
Read M numbers TRANSPORTED_LIST
Sort both the lists
Compare linearly (O(n))
Add missing numbers to MISSING_NUMBERS
Print set(MISSING_NUMBERS)

---

Algorithms:
How the Algorithm Works (Solution)
Write the Algorithm (Step by step procedure)
Write the Pcseucode (Test it with Flow chart)
Code it (Using Syntax/language like Java/C/Py)
Discuss efficiencies
Optimization
Applications

BUBBLE SORT

Start from of one 2 Ends (Left or Right). Assume from L to R
Compare consecutive elements
Swap the elements if left element is bigger
Continue to do this with every pair of elements until you reach end of unsorted array/list

# By doing so you put one element in its final position. (Note that this task has O(n) efficiency)

# Observe that while placing the last possible element in its final position, there is only one comparison.

#Thus we are ledt with onely one element which need not be sorted.
#Thus all one element array are always already sorted.

for i from 1st element position to position of last but one element in entire (I/P) array do:
for j from 1st ele position to last ele position in un-sorted array do:
compare elements at positions j and j+1
swap if ele at pos j is > ele at pos j+1
def bubble_sort(array):
for i in range(0, n-1):
for j in range(0, n-1-i):
if array[j] > array[j+1]:
array[j], array[j+1] = array[j+1], array[j]

The best case scenario of any sorting algorithm is when the elements of the I/P array are already fully or almost sorted.

The worst case scenario of any sorting algorithm is when the elements of the I/P array are already fully or almost sorted but we have to sort it in reverse order.

The BCE and WCE of the above solution is O(n2)
Because in both the cases, the number of conditions checked are same.

OPTIMIZED CODE:
While comparing the elements in any of the ith loop, if we find that there are Zero swaps, then definitely the given array is sorted. Hence we can stop the sorting process.

def bubble_sort(array):
swap_count = 0
condition_count = 0
for i in range(0, len(array)-1):
sorted = True
for j in range(0, len(array)-1-i):
condition_count += 1
if array[j] > array[j+1]:
array[j], array[j+1] = array[j+1], array[j]
swap_count += 1
sorted = False
print(array)
if sorted:
break
print(f'Swap Count = {swap_count}')
print(f'Condition Count = {condition_count}')

The BCE and WCE of the above solution are O(n) and O(n2) respectively. Because in both the cases, the number of conditions checked are different.

## In the worst of the worst case scenario is when the numbder os swaps and the number of conditions are same.

SELECTION SORT:
Let us select the ith smallest element

29, 23, 3, 7, 11, 13, 17, 5, 19, 2
i = 0
element = 2
index = 9

2, 3, 23, 7, 11, 13, 17, 5, 19, 29
i = 1
element = 3
index = 2

2, 3, 23, 7, 11, 13, 17, 5, 19, 29
i = 2
element = 5
index = 7

2, 3, 5, 7, 11, 13, 17, 23, 19, 29
i = 3
element = 7
index = 3

2, 3, 5, 7, 11, 13, 17, 23, 19, 29
i = 4
element = 11
index = 4

2, 3, 5, 7, 11, 13, 17, 23, 19, 29
i = 5
element = 13
index = 5

Starting from the ith element till last element do:
select the ith element as smallest element SMALL
and copy its index INDEX
from (i+1)th ele to last element, compare SMALL with jth element
if jth ele is smallesr than SMALL
Copy jth ele into SMALL
Copy j into INDEX
if i and INDEX are not same:
swap ith element with element at INDEX

def selection_sort(numbers):
for i in range(len(n)-1):
smaller_element = array[i]
index = i
for j in range(i+1, len(n)):
if array[j] < smaller_element:
smaller_element = array[j]
index = j
if i != index:
array[i], array[index] = array[index], array[i]

---

# Phase-2 Day-2 Tuesday 15-12-2026

## Merge Sort

Divide and Conquer Approach

23, 43, 22, 11, 12, 5, 0, 9, 15, 40, 4

23, 43, 22, 11, 12 5, 0, 9, 15, 40, 4

23 43 22 11 12

23 43 22 11 12

23 43 22 11 12
23 43 22 11 12 5 0 9 15 40 4
23 43 22 11 12 5 0 9 15 40 4
23 43 22 11 12 5 0 9 15 40 4
23 43 22 11 12 5 0 9 15 40 4
23 43 22 11 12 5 0 9 15 40 4

23 43 11 22 5 12 0 9 15 40 4

11 22 23 43 0 5 9 12 4 15 40

0 5 9 11 12 22 23 43 4 15 40
i j

0 4 5 9 11 12 15 22 23 40 43
k

Read the data in an array/list

## Divide Step:

```
Keep on dividing the array until each array is left with single element
```

## Conquer Step:

```
Assume the arrays to be merged are pointed by i and j
And the merged array with pointer k
Keep adding the elements in incresaing order
If any one of the i or j array exhausts then copy remaining elements from the other array
Repeat this procedure Recursively until all the arrays are merged into a single array
```

merge(array1, array2):
i = 0
j = 0
merged_array = []
k = 0
while i < len(array1) and j < len(array2):
if array1[i] < array2[j]:
merged_array[k] = array1[i]
i++
else:
merged_array[k] = array1[j]
j++
k++
merged_array.extend(array1[i:])
merged_array.extend(array2[j:])

merge_sort(array, low, high):
if low < high:
mid = (low + high) // 2
array1 = merge_sort(array, low, mid)
array2 = merge_sort(array, mid+1, high)
merge(array1, array2)

The Divide algorithm has O(LogN) efficiency
The conquer step has O(N) efficiency
Thus the merge sort has O(N LogN) efficiency

Note that in both the best and worst case scenarios, the divide job is the same.
The Conquer step too has same amount work to do.
Thus Merge sort has same efficiency for both best and worst cases.

## Hence Merge Sort has a synonym named STABLE SORTING TECHNIQUE.

# Insertion Sort

23 45 76 12 21 10 20 30 5 15
23
23 45
23 45 76
12 23 45 76
12 21 23 45 76
10 12 21 23 45 76  
10 12 20 21 23 45 76  
10 12 20 21 23 30 45 76
5 10 12 20 21 23 30 45 76
5 10 12 15 20 21 23 30 45 76

the outer for loop accesses each ele in the unsorted array
the inner while loop shifts elements in the sorted array

Read N
Read N elements of the array
for each element in the array starting from 2nd element:
copy ith element into TEMP
j = i-1
while j >= 0 and TEMP < array[j]:
array[j+1] = array[j]
j--
array[j+1] = TEMP

5 10 12 15 20 21 23 30 45 76
5
5 10 12 15 20 21 23 30 45 76

BCE of Insertion sort is O(N)
WCE of Insertion sort is O(N2)

Worst Possible Case:
5 10 12 15 20 21 23 30 45 76
5
10 5
12 10 5
20 15 12 10 5

---

Implement title method of string class.
Make only the 1st letter of every word in the string upper case.

---

##Leetcode 33 Solution

class Solution:
def search(self, nums: list[int], target: int) -> int:
for i in range(len(nums)):
if nums[i] == target:
return i
return -1

---

## LeetCode 55 Jump Game

```
class Solution:
    # def canJump(self, nums: list[int]) -> bool:
    def canJump(self, nums):
        for i in range(len(nums)):
            if i + nums[i] == len(nums)-1:
                return true
        return false
```
## LeetCode 41 First Missing Positive

class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        temp_nums = sorted(nums)
        j = 1
        while i < len(nums):
            if temp_nums[i] > 0:
                if j != temp_nums[i]:
                    return j
                else:
---
# Phase-2 Day-3 Wednesday 16-12-2026

## Stack and Queue

What is a Stack?
It is a DS that works on LIFO (FILO) Principle

Applications of Stack:
1. In ReDo UnDO in Text Editors
2. The Functions in all programming languages work using Stack (Stack based environment)
3. Recursion works using Stack
4. DFS (Deapth First Search) algorithm works using Stack.
5. All Arithmetic Expressions are evaluated using Stack. That is the expressions written iusing infix notation are 1st converted to postfix and then it is evaluated. This is to implement Broadmas rule.

Menu based program to implement a Stack
Operations on a Stack:
push and pop
Both operations are done on Top of the Stack
There is only one end/entry to a Stack
To know which element is on the top, we use a Stack Pointer

Menu:
1: Push, 2:Pop, 3:ListElements 4:TopElement 5:Exit

