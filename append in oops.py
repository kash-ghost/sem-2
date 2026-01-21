#a,r,w,r+,+r,w+,+w,+a,A+
#a=append
#r=read
#w=write
#+=bytes
obj=open('example.txt','w')
obj.write('This is simulation game settings \n does not represent real life \nplease play in moderation \n take frequent breaks')
obj.close()
obj1=open('example.txt','r')
print(obj1.read(10))    #purple braket m numberic value pass krne s utne byte ka data argument pass hoga...
print(obj1.readlines(2))
obj1.close()
#write()=jb single string ko likhna ho... and writelines()= jb multiple strings ko likhna ho...ex=['hi','bye','why',....]
# read() and readline() bhi exist krta h
#\n for the next line == escape character h...   
# we can use ==>with open to avoid the us eof obj.close() ###helpful tips
# seek(7,0) bracketv m positions h  