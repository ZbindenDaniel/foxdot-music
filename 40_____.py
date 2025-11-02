p0 >> pluck([1,3,3,1],sus=1/4, dur=[.5,1.5], echo=3/4, oct=4, ).every([4,2], 'stutter',2)


p1 >> bass([3,5,[5,5,7]],dur=[1,1,1,1/2,1/2],sus=.5,delay=.5, amp=.3)

p2 >> play("X",dur=var([1,1/4],[15,1,30,2]),sample=8)

#p3 >> quin(dur=var([1,1/2],[12,4]),amp=.2).every(5, 'offadd',2).stop()

p4 >> gong([0,3],dur=2,echo=3.5,amp=.4).stop()#.never( 'reverse')

####

a0 >> play("s",sus=1/4, dur=[.5,1.5], echo=3/4, oct=4, ).every([4,2], 'stutter',2)

a1 >> play("w",dur=[1,1/2,1/2,1,1], amp=.1, echo=1, echotime=4, sample=[0,0,0,3], rate=[.8,1])

#a2 >> dub([2,4,5,3,4,2,4,1,2,3],dur=2, amp=.2, rate=.5, sus=2).stop()

d = var([4,2,4],[4,2,2])
a3 >> play("g", dur=[1],rate=var([.5,.4,.3,.3],d), amp=.6)

#a3 >> play("g", dur=[1],rate=var([.5,.4,.3],d), amp=.6)

print(SynthDefs)
