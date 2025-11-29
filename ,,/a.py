n = int(input())
matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

max_value = matrix[0][0]
for row in matrix:
    for x in row:
        if x > max_value:
            max_value = x

print(max_value)
 
