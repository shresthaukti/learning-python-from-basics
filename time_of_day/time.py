import time
t = time.strftime('%H:%M:%S')
m="morning"
n="noon"
a="afternoon"
e="evening"
ni="night"
mi="midnight"

print(t)
if t < time.strftime("12:00:00") and t >time.strftime("00:00:00"):
    print(m)
elif t == time.strftime("12:00:00"):
    print(n)
elif t >= time.strftime("12:00:00") and t <=time.strftime("16:00:00"):
    print(a)
elif t>=time.strftime("16:00:00") and t <=time.strftime("19:00:00"):
    print(e)
elif t >= time.strftime("19:00:00") and t <=time.strftime("23:59:59"):
    print(ni)
else:
    print(mi)