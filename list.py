nums_list=[]
while True:
    number_input = input("Enter an item to add to the list (or type 'end' to finish): ")
    if number_input== 'end':
        break

    nums_list.append(number_input)

print("list:", nums_list)    
print(f"{min(nums_list)} is the minimum element of your list")
print(f"{max(nums_list)} is the minimum element of your list")