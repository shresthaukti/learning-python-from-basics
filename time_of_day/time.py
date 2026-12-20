import time
t = int(time.strftime('%H'))
m="morning"
n="noon"
a="afternoon"
e="evening"
ni="night"
mi="midnight"

print(t)
if t == 0:
    print(mi)
elif t < 12:
    print(m)
elif t ==12:
    print(n)
elif t <=16:
    print(a)
elif t <=19:
    print(e)
else:
    print(ni)
