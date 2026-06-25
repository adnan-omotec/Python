r = open('sphere.txt',mode='r')
w=open('cube.txt',mode='w')

# print(x.name)
# print(x.mode)

y=r.read()
w.write(y)

r.close()
w.close()
