principal=float[input('enter a amount-')]
time=int(input('number of years-'))
rate=float(input('entewr rate of interest-'))
rate1=rate/100
rate1==rate
for time in range(1,time+1):
    interest=principal*rate1
    total_amount +=interest
    print(f'after year {time}:total interest {interest}1')
    print('\ntotal amount to be paid after;time;total_amount')