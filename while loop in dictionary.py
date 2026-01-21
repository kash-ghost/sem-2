xyz={1:'apple',2:'banana',3:'orange',4:'grapes',5:'kiwi',6:'papaya',7:'pineapple',8:'mango',9:'berry',10:'guvava'}
kkey=list(xyz.keys())
i=0
while i<len(xyz):
   key=kkey[i]
   value=xyz[key]
   print(f'the key is {key} the vaalue is {value}')
   i+=1