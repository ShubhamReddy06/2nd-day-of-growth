n = int(input("Enter number of rows: "))

triangle = []

for i in range(n):
    row = [1]   # first element is always 1

    if i > 0:
        prev_row = triangle[i - 1]

        for j in range(1, i):
            row.append(prev_row[j - 1] + prev_row[j])

        row.append(1)  # last element is always 1

    triangle.append(row)

# print the triangle
for row in triangle:
    print(row)
