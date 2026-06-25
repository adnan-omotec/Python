# r=open('123.txt',mode='r')
# x=r.readlines()
# print(x)

w=open('child.txt',mode='w')
w.write(x)
print(w.name)
print(w.mode)


# r.close()
w.close()
