subject1=int(input('enter your marks subject1? '))
subject2=int(input('enter your marks subject2? '))
subject3=int(input('enter your marks subject3? '))
subject4=int(input('enter your marks subject4? '))
subject5=int(input('enter your marks subject5? '))
total=subject1+subject2+subject3+subject4+subject5
percentage=total/500*100
if percentage<=40:
    print('the student has failed')
else:
    print('the student have passed')
print(f'the total marks is {total} and the percentage obtained is{percentage}%')
