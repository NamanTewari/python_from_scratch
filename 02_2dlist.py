# how to make a n*n matrix in python
n = int(input("Enter the number of rows "))
arr =[]
for i in range(n):
    row = list(map(int,input().split()))
    arr.append(row)

# making n*m matrix in python

n  , m = map(int,input().split())
arr =[]
for i in range(n):
    arr.append(list(map(int,input().split())))