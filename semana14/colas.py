from collections import dequeue
lsita=[1,2,3]
x=dequeue(lsita)
x.append(4)
print(x)
x.appendleft(5)
print(x)
x.pop()
print(x)
x.popleft()
print(x)    
