n = int(input())
my_list = []

for _ in range(n):
    my_list.insert(0, 1)

print(my_list[:100])

print(f"list length: {len(my_list)}")