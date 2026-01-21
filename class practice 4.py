list=[10,20,30,40,50,60,70,80,90,100]
finding=int(input('enter a number to search in the list - '))
index=list.index(finding)
if finding in list:
    print(f'the number {finding} is present in the list')
    print(f'the index is {index}')
else:
    print(f'the number {finding} is not present in the list')
