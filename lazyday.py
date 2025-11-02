p0 >> pluck([1,3,3,1],sus=1/4, dur=[.5,1.5], echo=3/4, oct=4, ).every([4,2], 'stutter',2)

p1 >> bass([3,5,[5,5,7]],dur=[1,1,1,1/2,1/2],sus=.5,delay=.5, amp=.3, room=3, mix=.1,lpf=800)

p2 >> play("X",dur=var([1,1/4],[15,1,30,2]),sample=8)

#p3 >> quin(dur=var([1,1/2],[12,4]),amp=.2).every(5, 'offadd',2).stop()

p4 >> gong([0,3],dur=2,echo=3.5,amp=.4).stop()#.never( 'reverse')

####

a0 >> play("s",sus=1/4, dur=[.5,1.5], echo=3/4, oct=4, ).every([4,2], 'stutter',2).stop()

a1 >> play("w",dur=[1,1/2,1/2,1,1], amp=.1, echo=1, echotime=4, sample=[0,0,0,3], rate=[.8,1])

#a2 >> dub([2,4,5,3,4,2,4,1,2,3],dur=2, amp=.2, rate=.5, sus=2).stop()


###3 !!!!!
#-->

a6 >> play("s",sus=1/4, dur=[.5,[1.5,1.5,2.5]], echo=3/4, oct=4,amplify=linvar([1,0],32) ).every([4,2], 'stutter',2)

d = [[1,2,1],[1,2],1]
a3 >> play("g", dur=[1,[.5,1],[1,1.5]],rate=var([.5,.4,.25],d),echo=[1,0,1], echotime=4, amp=.6, formant=linvar([0,.3],64))#=var([0,.1,0,.2,.0],[32,16,64,8,16]))

a4 >> play("X",dur=2,amp=1, rate=.5, pan=[1,-1,.5,-.5,0])

a5 >> blip([1,1,1,[[2,3],[2,3],[2,3],[2,3],2,2,2,2,2,2,2,2,3,3,3,3]], dur=1/4, amp=.2, rate=var([.8],[1]), sus=2, amplify=linvar([0,1],[12,24,36]))

#a3 >> play("g", dur=[1],rate=var([.5,.4,.3],d), amp=.6)

a7 >> play("n", sample=5, dur=var([2,.5,1,1/4],[[8,32],4,2,1,12,2,4,1]), amp=.6)

a8 >> sinepad([[1,1,1,3],[3,3,3,1],2,2,4,4],amp=.9, chop=2, dur=[1.5,.5,1,1], delay=.5)

print(SynthDefs)
