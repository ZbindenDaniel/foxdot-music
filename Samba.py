
b=var([1/3,rest(1/3),2/3,rest(2/3)],[1,7])
a = P[1/3,1/3,1/3,b,1/3]
p0 >> zap(oct=4, dur=a, sus=a, formant=.3)

p2 >> play("s", dur=[2/3,[rest(2/3),2/3],2/3,2/3,2/3,rest(2/3)], rate=[-1,1], delay=(0,1), sample=0)

p3 >> play("v", dur=[2,2,2,1,1], echo=1/3, echotime=4, sample=4, amp=.2, delay=2/3)

p4 >> play("d", dur=[1/3], amp=.1)

p1 >> sitar([0,1,2],dur=a,delay=2).stop()

print(Sy)
