n = int(input("Enter the number "))
# input in list in python
arr = list(map(int,input().split()))

# actual list print
for i in range(n):
    print(arr[i] , end = " ")
print()


# reverse 
print("The reversed list is ")
arr.reverse()
# print reverse list
print(arr)

