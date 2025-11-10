li = [3, 2, 2, 1, 1, 1]
new_list = []
for item in li:
    if item not in new_list:
        new_list.append(item)

print(new_list)
