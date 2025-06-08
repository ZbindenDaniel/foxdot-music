print(SynthDefs)

mc = [1,3,5,1]
md = PDur(3,8)
p1 >> marimba(var(mc,4), dur=md, amp=.4)

d1 >> play("X...", amp=.2)
d2 >> play("x.", amp=.2)
d3 >> play("---[--]", amp=.4,dur=.5,echo=16, pan=[1,-1])

p2 >> zap(var(mc,[1,4,1,2]),dur=.5,echo=.25,echotime=4, amp=.2)#.every(8, 'offadd',2)

b1 >> bass(var(mc,8), echo=4, echotime=16,amp=.2)

mc2 = [3,1]
p3 >> sinepad(var(mc2,[1,.5,2]),dur=.25,amp=.6, pan=[-1,1]).every(4, 'offadd',3)

dd = [.5,[rest(1.5),rest(.5),.5]]
d5 >> play("r...", dur=1, amp=.1, room=4, echo=.5, echotime=16).every(6, 'stutter',3)

b2 >> jbass(mc+mc2, dur=PDur(3,8), amp=.3)#.every(3, 'stutter',2)

p4 >> pads(amp=.2, dur=.25).follow(b2)


p1.stop()
p2.stop()
b1.stop()
b2.stop()
#d5.stop()
d3.stop()
d1.stop()
d2.stop()


