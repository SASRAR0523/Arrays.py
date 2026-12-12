# print all pairs in the array

n = int(input("Enter array size : "))
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        print(arr[i],arr[j])

#print the pairs with sum k

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

for i in range(n):
    for j in range(i+1,n):
        if arr[i]+arr[j] == k:
            print(arr[i],arr[j])      

#Find pairs of even numbers from the given array. 
#Both the number in a pair should be even numbers.

n = int(input())
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        if arr[i]%2 == 0 and arr[j] == 0:
            print(arr[i],arr[j])

#Find pairs of odd numbers from the given array. 
#Both the number in a pair should be odd numbers.

n = int(input())
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        if arr[i] % 2 != 0 and arr[j] % 2 != 0:
            print(arr[i],arr[j])
            
#Find pairs of numbers from the array whose product is equal to a given target value.

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

for i in range(n):
    for j in range(i+1,n):
        if arr[i] * arr[j] == k:
            print(arr[i],arr[j])

#Print all pairs of numbers from the input array whose sum is greater than the sum value k.

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

for i in range(n):
    for j in range(i+1,n):
        if arr[i] + arr[j] > k:
            print(arr[i],arr[j])

#Print all pairs of numbers from the input array whose sum is less than the target value k.

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

for i in range(n):
    for j in range(i+1,n):
        if arr[i] + arr[j] < k:
            print(arr[i],arr[j])

#Count the number of all possible pairs that can be formed from the given array.

n = int(input())
arr = list(map(int,input().split()))

count = 0

for i in range(n):
    for j in range(i+1,n):
        count += 1

print(count)

#Print all pairs of numbers from a given array where the sum of the pair is a prime number

n = int(input())
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        total = arr[i] + arr[j]
        prime = True

        if total < 2:
            prime = False
        else:
            for k in range(2,total):
                if total % k == 0:
                    prime = False
                    break

        if prime:
            print(arr[i],arr[j])
            
#Given an array of integers of size N, print all the elements which are odd.

n = int(input())
arr = list(map(int,input().split()))

odd = []
for x in arr:
    if x%2 != 0 :
        odd.append(x)

if len(odd) == 0:
    print("None")
else:
    print(*odd) 

#Given an array, rotate the array to the right by k steps, where k is non-negative.

n,k = map(int,input().split())
arr = list(map(int,input().split()))

k = k % n

if k == 0:
    print(*arr)
else:
    print(*(arr[-k:] + arr[:-k]))


#Given an array of integers of size N, find and display the 
# second largest element present in the array

n = int(input())
arr = list(map(int,input().split()))

arr.sort()

print(arr[-2])

Pairs with First Value Smaller
Description
Print all pairs of numbers from a given array where the first value is strictly smaller than the second value.

Input Format
The input consists of a single line containing the length of the array, followed by a second line containing space-separated integers.

Output Format
Print each pair of numbers on a new line, separated by a space.

n = int(input())
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        if arr[i] < arr[j]:
            print(arr[i],arr[j])

#Given an array of integers and a value k, write a program to reverse the array starting from index k to the end of the array.

n ,k = map(int,input().split())
arr = list(map(int,input().split()))

arr[k:] = arr[k:][::-1]

print(*arr)


#Given an array of integers, your task is to find and print the sum of the largest and smallest elements in the array.

n = int(input())
arr = list(map(int,input().split()))

print(min(arr) + max(arr))

#Given an array of size N, print all the pairs present in the array.

n = int(input())
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        print(arr[i],arr[j])

#Given an array of size N, print the sum of each pair present in the array.

n = int(input())
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        print(arr[i]+arr[j])

#Given an array of size N, print the difference of each pair present in the array.

n = int(input())
arr = list(map(int,input().split()))

if n < 2:
    print("None")
else:
    for i in range(n):
        for j in range(i+1,n):
            print(abs(arr[i]-arr[j]))

#Given an array of integers with a size of N, print all the pairs whose sum is less than K.

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

for i in range(n):
    for j in range(i+1,n):
        if arr[i] + arr[j] < k:
            print(arr[i],arr[j])

#Given an array of size N, print all the pairs whose first value is greater than K.

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

found = 

for i in range(n):
    for j in range(i+1,n):
        if arr[i] > k:
            print(arr[i],arr[j])

Input Format
The first line contains two integers N and S, where N is the size of the array 'ARR' and S is the required sum.

The second line contains N space-separated integers representing the array 'ARR'.

Output Format
Print each pair on a new line, where each pair consists of two integers separated by a space.

n,m = map(int,input().split()
arr = list(map(int,input().split()))

pairs = []

for i in range(n):
    for j in range(i+1,n):
        if arr[i] + arr[j] == m:
            a = min(arr[i],arr[j])
            b = max(arr[i],arr[j])
            pairs.append((a,b))

pairs.sort()

for a,b in pairs:
    print(a,b)

#Input Format
#The first line contains integers representing the nodes of the first linked list, ending with -1 to signify the end. The second line contains integers representing the nodes of the second linked list, ending with -1.

#Output Format
#Print the merged sorted linked list as space-separated integers, ending with -1.

a = list(map(int, input().split()))
b = list(map(int, input().split()))

a.remove(-1)
b.remove(-1)

c = a + b
c.sort()

print(*c, -1)

#Count the number of unique elements in an ascending sorted array.

n = int(input())
arr = list(map(int, input().split()))

count = 1
unique = 0

for i in range(1, n):
    if arr[i] == arr[i - 1]:
        count += 1
    else:
        if count == 1:
            unique += 1
        count = 1

if count == 1:
    unique += 1
                                                
print(unique)   

#Rearrange the array by moving all -1 elements to the beginning while maintaining
#  the relative order of positive integers.

import sys

data = list(map(int, sys.stdin.read().split()))

# if first number is size, skip it
if len(data) > 1 and data[0] == len(data) - 1:
    arr = data[1:]
else:
    arr = data

neg = []
pos = []

for num in arr:
    if num == -1:
        neg.append(num)
    else:
        pos.append(num)

result = neg + pos
print(*result)

#Rearrange the array by moving all 0 elements to the beginning while maintaining
#  the relative order of positive integers.

import sys

data = list(map(int, sys.stdin.read().split()))

# handle case where first number is size
if len(data) > 1 and data[0] == len(data) - 1:
    arr = data[1:]
else:
    arr = data

zeros = []
others = []

for num in arr:
    if num == 0:
        zeros.append(num)
    else:
        others.append(num)

result = zeros + others

print(*result)

#Rearrange the array by moving positive integers to the beginning and negative integers to 
# the end while maintaining their relative order.

import sys

data = list(map(int, sys.stdin.read().split()))

# handle case where first number is size
if len(data) > 1 and data[0] == len(data) - 1:
    arr = data[1:]
else:
    arr = data

pos = []
neg = []

for num in arr:
    if num >= 0:  
        pos.append(num)
    else:
        neg.append(num)

result = pos + neg
print(*result)

#Rearrange the array by moving -1 elements to 
# the end while maintaining the relative order of positive integers.

n = int(input())
arr = list(map(int, input().split()))

pos = []
neg = []

for num in arr:
    if num == -1:
        neg.append(num)
    else:
        pos.append(num)

result = pos + neg

print(*result)

#Rearrange the array by moving 0 elements to 
# the end while maintaining the relative order of positive integers.

n = int(input())
arr = list(map(int,input().split()))

non_zeros = []
zeros = []

for num in arr:
    if num == 0:
        zeros.append(num)
    else:
        non_zero.append(num)

result = non_zero + zeros

print(*result)

#Find the number of times a given integer is repeated in a sorted array.

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

count = 0

for num in arr:
    if num == k:
        count += 1

print(count)

#Given an array of integers, find and print the Kth largest element in the array.

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

arr.sort(reverse=True)

print(arr[k - 1])

#Write a program that rotates an array of integers to the left by a given number of positions.

n, d = map(int, input().split())
arr = list(map(int, input().split()))

d = d % n

result = arr[d:] + arr[:d]

print(*result)

#Calculate the sum of all subarrays of given size from a given array.

k = int(input())
n = int(input())
arr = list(map(int,input().split()))

for i in range(n - k+1):
    total = 0

    for j in range(i,i+k):
        total += arr[j]
            
    print(total, end=" ") 

#Given two arrays of integers, find and print their intersection. The intersection of two arrays consists of all the elements that are present in both arrays. 
#Each element in the output should appear as many times as it shows in both arrays.

n = int(input())
arr1 = list(map(int,input().split()))

m = int(input())
arr2 = list(map(int,input().split()))


count = {}

for num in arr1:
    count[num] = count.get(num, 0) + 1

result = []

for num in arr2:
    if count.get(num, 0) > 0:
        result.append(num)
        count[num] -= 1
result
print(*result)

#Given an integer array 'ARR' of size 'N' and an integer 'S', return the list of all pairs of elements such that the sum of each pair equals 'S'. 
#Each pair should be sorted, with the first value less than or equal to the second value. 
#The list of pairs should be sorted in non-decreasing order of their first values, and in case of ties, the pair with the smaller second value should come first.

n, m = map(int, input().split())
arr = list(map(int, input().split()))

pairs = []

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] + arr[j] == m:
            pairs.append((min(arr[i], arr[j]), max(arr[i], arr[j])))

pairs.sort()

for a, b in pairs:
    print(a, b)

#Given an array of integers of size N, find and display the second largest element present in the array.

n = int(input())
arr = list(map(int,input().split()))

arr.sort()

print(arr[-2])

#Given two arrays of integers, find and print their intersection.
#The intersection of two arrays consists of all the elements that are present in both arrays. 
#Each element in the output should appear as many times as it shows in both arrays.

n = int(input())
arr1 = list(map(int,input().split()))

m = int(input())
arr2 = list(map(int,input().split()))


count = {}

for num in arr1:
     count[num] = count.get(num, 0) + 1

result = []

for num in arr2:
    if count.get(num, 0) > 0:
        result.append(num)
        count[num] -= 1
result
print(*result)

#Print all pairs of numbers from a given array where the first value is strictly smaller than the second value.

n = int(input())
arr = list(map(int,input().split()))

for i in range(n):
    for j in range(i+1,n):
        if arr[i] < arr[j]:
            print(arr[i],arr[j])

#Write a program that rotates an array of integers to the left by a given number of positions.

n, d = map(int, input().split())
arr = list(map(int, input().split()))

d = d % n

arr = arr[d:] + arr[:d]

print(*arr)

#

import sys

def solve():
    data = sys.stdin.read().split()
    idx = 0
    N = int(data[idx]); idx += 1
    A = int(data[idx]); idx += 1
    B = int(data[idx]); idx += 1
    P = list(map(int, data[idx:idx + N])); idx += N

    # dp[i] = max XP obtainable starting from monster index i (0-indexed) to the end
    dp = [0] * (N + 1)  # dp[N] = 0, no monsters left

#You are given an array of integers. Your task is to find and return the third-largest element in the array. 
#If the array contains less than three elements, return the maximum element.

n = int(input())
arr = list(map(int,input().split()))

arr = list(set(arr))
arr.sort(reverse=True)

if len(arr) < 3:
    print(arr[0])
else:
    print(arr[2])

#Find the longest subarray in a given array whose sum is equal to a specified value K.

k = int(input())
n = int(input())
arr = list(map(int, input().split()))

longest = []

for i in range(n):
    total = 0

    for j in range(i, n):
        total += arr[j]

        if total == k:
            if j - i + 1 > len(longest):
                longest = arr[i:j+1]

if longest:
    print(*longest)
else:
    print("No subarray found.")

# Write a program that takes an integer n and an array of n integers as input and returns the contiguous subarray with the largest sum along with the sum.

n = int(input())
a = list(map(int, input().split()))

current = a[0]
maximum = a[0]

start = 0
best_start = 0
best_end = 0

for i in range(1, n):

    if a[i] > current + a[i]:
        current = a[i]
        start = i
    else:
        current = current + a[i]

    if current > maximum:
        maximum = current
        best_start = start
        best_end = i

print(maximum)

for i in range(best_start, best_end + 1):
    print(a[i], end=" ")

# Given an array of float values with a size of N, write a program to display all the elements contained within the array.

n = int(input())
arr = list(map(float,input().split()))

for x in arr:
    print(x, end = " ")

# Given an array of integer values of size N, print all the elements present in the array in reverse order.

n = int(input())
arr = list(map(int,input().split()))

for i in range(n - 1,-1,-1):
    print(arr[i],end= " " )

# Given an array of integers of size N, print all the elements present at even indices.

n = int(input())
arr = list(map(int,input().split()))

for i in range(0,n,2):
    print(arr[i],end = " ")

# Given an array of integers of size N, print all the elements present at odd indices.

n = int(input())
arr = list(map(int,input().split()))

if n < 2:
    print("None")
else:
    for i in range(1, n, 2):
        print(a[i], end=" ")

# Given an array of integers with a size of N, find and print all the pairs having positive and negative values of a number that exists in the array.

n = int(input())
arr = list(map(int,input().split()))

s = set(arr)
used = set()
found = False

for num in arr:
    if num in used:
        continue

    if -num in s:
        print(num, -num)
        found = True
        used.add(num)
        used.add(-num)

if not found:
    print("No pairs found")

# Given an array of integers with a size of N, print all the pairs whose product is negative.

n = int(input())
arr = list(map(int, input().split()))

found = False

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] * arr[j] < 0:
            print(arr[i], arr[j])
            found = True

if not found:
    print("No pairs found")

# Given an array of integers with a size of N, print all the pairs whose sum is greater than K.

n = int(input())
arr = list(map(int, input().split()))
k = int(input())

found = False

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] + arr[j] > k:
            print(arr[i], arr[j])
            found = True

if not found:
    print("No pairs found")

# Given an array of integers with a size of N, print all the pairs where both the first and second value are factors of K.

n = int(input())
arr = list(map(int, input().split()))
k = int(input())

found = False

for i in range(n):
    for j in range(i + 1, n):
        if k % arr[i] == 0 and k % arr[j] == 0:
            print(arr[i], arr[j])
            found = True

if not found:
    print("No pairs found")

# Given an array of integers with a size of N, print all the pairs whose difference(first-second) is negative.

n = int(input())
arr = list(map(int, input().split()))

found = False

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] - arr[j] < 0:
            print(arr[i], arr[j])
            found = True

if not found:
    print("No pairs found")

# A video player character competes in a hurdle race with varying heights. The character can jump a maximum height
# naturally and can take a magic potion to increase the jump height. The task is to find how many doses of potion 
# the character must take to jump all hurdles, or return 0 if they can already clear all hurdles.

def solve():
        # Read n and k
    n, k = map(int, input().split())
    heights = list(map(int, input().split()))

    max_height = heights[0]
    for i in range(1, n):
        if heights[i] > max_height:
            max_height = heights[i]


    if max_height <= k:
        print(0)
    else:
        doses_needed = max_height - k
        print(doses_needed)


solve()

# Given an array representing the stock prices of each day, find the maximum profit you can achieve by buying and 
# selling the stock any number of times. Note that you must sell the stock before buying again, and you cannot hold multiple stocks at the same time.

n = int(input())
prices = list(map(int, input().split()))

profit = 0

for i in range(1, n):
    if prices[i] > prices[i - 1]:
        profit += prices[i] - prices[i - 1]

print(profit)

# Given an array arr[] of distinct elements of size n that is sorted and then rotated around an unknown point, 
# the task is to check if the array has a pair with a sum equal to a given target.

 n = int(input())
arr = list(map(int, input().split()))
target = int(input())

print("true" if any(arr[i] + arr[j] == target for i in range(n) for j in range(i + 1, n)) else "false")

# Write a program to rotate an array by k positions to the right.

n, k = map(int, input().split())
arr = list(map(int, input().split()))

k %= n
arr = arr[-k:] + arr[:-k]

print(*arr)

# You are given an array/list `ARR` consisting of `N` integers. Your task is to find the majority element in the array. 
# If there is no majority element, print `-1`. A majority element is an element that appears more than `floor(N / 2)` times in the array.

T = int(input())

for _ in range(T):
    n = int(input())
    arr = list(map(int, input().split()))

    majority = -1

    for x in set(arr):
        if arr.count(x) > n // 2:
            majority = x
            break

    print(majority)
# You are given an array of integers. Your task is to find the maximum sum among all possible subarrays using a queue-based approach.
# A subarray is a contiguous part of the array.

n = int(input())

if n == 0:
    print(0)
else:
    arr = list(map(int, input().split()))

    current = maximum = arr[0]

    for x in arr[1:]:
        current = max(x, current + x)
        maximum = max(maximum, current)

    print(maximum)

# For a given integer array 'ARR' of size 'N' containing all distinct values, find the total number of inversions.
# An inversion is defined for a pair of integers in the array when 'ARR[i] > ARR[j]' and 'i < j'.

n = int(input())
arr = list(map(int, input().split()))

count = 0

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] > arr[j]:
            count += 1

print(count)

##################

T = int(input())

for _ in range(T):
    n = int(input())
    arr = list(map(int, input().split()))

    i = 0
    while i < n:
        x = arr[i]

        if 1 <= x <= n and arr[x - 1] != x:
            arr[i], arr[x - 1] = arr[x - 1], arr[i]
        else:
            i += 1

    for i in range(n):
        if arr[i] != i + 1:
            print(i + 1)
            break
    else:
        print(n + 1)

# You are given an array of $N$ integers representing chocolate packets on a conveyor belt, where empty packets are represented by 0.
# Your task is to find all the empty packets (0) and push them to the end of the array while maintaining the exact relative order of the non-zero packets.Input Format

n = int(input())
arr = list(map(int, input().split()))

pos = 0
for i in range(n):
    if arr[i] != 0:
        arr[pos], arr[i] = arr[i], arr[pos]
        pos += 1

print(*(arr))

# Write a program to find the largest element in a given array.

n = int(input())
arr = list(map(int, input().split()))

print(max(arr))

# Find the Third Largest Element in an Array

 
n = int(input())
arr = list(map(int, input().split()))

arr = list(set(arr))
arr.sort(reverse=True)

if len(arr) >= 3:
    print(arr[2])
else:
    print("Not Possible")

# Given a sorted array of integers, print all the elements of the array that are perfect squares.

n = int(input())
arr = list(map(int, input().split()))

found = False

for i in arr:
    if i >= 0:
        if int(i ** 0.5) ** 2 == i:
            print(i, end=" ")
            found = True

if not found:
    print(-1)

# Given a sorted array of integers, print the elements that appear more than once in the array.

n = int(input())
arr = list(map(int, input().split()))

result = []

for i in range(n - 1):
    if arr[i] == arr[i + 1] and arr[i] not in result:
        result.append(arr[i])

if len(result) == 0:
    print(-1)
else:
    print(*result)

# Print all possible subarrays of size K from a given array.

k = int(input())
n = int(input())

arr = list(map(int, input().split()))

for i in range(n-k+1):
    for j in range(i,i+k):
        print(arr[j],end=" ")
    print()

# Given an array of N integers, count the number of distinct values that occur more than once and the number of distinct values that occur exactly once.
# A repeated value is counted only once even if it appears multiple times in the array. A non-repeated value is a value whose frequency is exactly one.
# The task is to print two integers: the count of repeated distinct values followed by the count of non-repeated distinct values.

n = int(input())
arr = list(map(int, input().split()))

freq = {}

for num in arr:
    freq[num] = freq.get(num, 0) + 1

repeated = 0
non_repeated = 0

for count in freq.values():
    if count > 1:
        repeated += 1
    else:
        non_repeated += 1

print(repeated, non_repeated)

# Given an array of positive integers and a value M, find the smallest number X in the array such that X + Y = M. Y is any number in the array other than X. Print X and Y.

n = int(input())
arr = list(map(int, input().split()))
m = int(input())

s = set(arr)

for x in sorted(arr):
    y = m - x

    if y in s and (y != x or arr.count(x) > 1):
        print(x, y)
        break
# Design a program that reads an array of N integer values and prints the occurrence of all elements in the array.

n = int(input())
arr = list(map(int, input().split()))

freq = {}

for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for i in freq:
    print(str(i) + ":" + str(freq[i]))

# You are given a 2D array of integers. Your task is to find and print the sum of each row and each column of the array.


m, n = map(int, input().split())

a = [list(map(int, input().split())) for _ in range(m)]

print("Row sums:")
for row in a:
    print(sum(row))

print("Column sums:")
for j in range(n):
    print(sum(a[i][j] for i in range(m)))

# You are given a 2D matrix of integers. Your task is to calculate and print the sum of the outer layer and the sum of the inner layer of the matrix.
# The outer layer includes the boundary elements (first and last rows, first and last columns). The inner layer includes the elements not
# part of the outer layer (i.e., those fully surrounded by other elements).

r, c = map(int, input().split())

outer = 0
inner = 0

for i in range(r):
    a = list(map(int, input().split()))

    for j in range(c):
        if i == 0 or i == r-1 or j == 0 or j == c-1:
            outer += a[j]
        else:
            inner += a[j]

print("Outer Layer:", outer)
print("Inner Layer:", inner)

# Given an array of integers and a target value, find the index values of all pairs in the array whose sum equals the target value.

n = int(input())
arr = list(map(int, input().split()))
target = int(input())

found = False

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] + arr[j] == target:
            print(i, j)
            found = True

if not found:
    print("No pairs found")





