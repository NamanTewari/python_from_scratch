n , m = map(int , input().split())
arr = []
for i in range(n):
    row = list(map(int , input().split()))
    arr.append(row)

print()

print("The 2d arrays is ")


# iterate the 2d list

for i in range(n):
    for j in range(m):
        print(arr[i][j] , end =" ")
    print()