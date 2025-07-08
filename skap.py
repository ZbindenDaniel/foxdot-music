Clock.bpm=80

b = PRhythm([2,(3,8)])
print(b)

print(sum(b))

p0 >> sawbass(dur=b, sus=1, amp=.8, lpf=1000)

p1 >> play("...[----]....")

p2 >> play("..(R.R[RR.R]).....")

p3 >> play("..X.", echo=1/8, echotime=4)

p4 >> klank([1,2,3,4],dur=16,amp=.5).stop()

p5 >> pads([0,0,[1,1,1,3],0,[1,0,0,0],0],amp=.2,dur=var([6/8,2/8],1))

p6 >> keys([0,1,2,[4,4,5]], dur=b).every(6,'offadd',2)

p7 >> play("s.k.a..P", rate=[.8,.8,-.8,-.8], dur=var([1/8,rest(4)],[1,2,2]))

p8 >> razz(chop=[8,8,4,4,16])

print(SynthDefs)
