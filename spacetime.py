m=[1,1,1,1/3,1/3,1/3]
p0 >> bass(3.5,dur=m, rate=1, lpf=1200, slide=0,sus=m, oct=4, echo=[(1,[1.5,2]),0], room=1, mix=.0 ,amp=.4)

p1 >> play("s", dur=2/3, delay=2/3, pan=linvar([1,-1],8))

p2 >> play("u", dur=var([2,4/3,1],[9,3,4]), echo=(2/3,1), rate=1)

p3 >> play("V",dur=[3,1,4], room=2, sample=2)#var(P[:8],1))

p4 >> swell([5,1,2],dur=([4,4,(4,6)],8,2),sus=4, room=1, mix=.2).stop()

p5 >> swell([[5,5,3],1,2],dur=(4,8,[(1,2),2]),sus=4, room=1, mix=.2, amp=.4)

p6 >> marimba(dur=[2/3,1/3], echo=1/3, echotime=3).stop()

p7 >> klank([1,2,3], dur=2).stop()

p8 >> feel([1,2,4,2], dur=1, chop=[2,4,2,2,4,4,2,1])

print(SynthDefs)
