## du tata du tata du da da
p1 >> pads([1,2,3,(4,5)],dur=[1,1,rest(1),1],coarse=3, chop=[16,8,8,16])

#rythm 
d1 >> play("x[ii]xox[o,x]xo", chop=0, sample=4 ,amp=.2)

d2 >> play("x[ii]xox[o,x]xo", sample=4 ,amp=.2, dur=[1,1,rest(1),1],coarse=3)

# du dumdum
p3 >> play("w", amp=0.8, echo=0.8, dur=2, echotime=4, sample=5,).stop()


#dub

p4 >> play("x- o", dur=0.5,room=1,mix=0.4,echo=0.6,echotime=4)

# this and then
d1 >> play("s", dur=1, amp=1, echo= 0.95, echotime=8,room=1,mix=0.5)

# later
d1 >> play("i", dur=1, amp=0.8).stop()


## Player methods that can be used with every effectively are reverse, rotate, shuffle, jump, and stutter.


p4 >> play(".XX.", dur=1/4, echo=.0, room=1.0, sus=1, lpf=1400,echotime=5, amp=linvar([1,5,1],64)).every(4, 'jump')
p5 >> play("as.E", sample=3, dur=2, echo=.1,  room=1.2, sus=1.9, lpf=3400, echotime=0).every(6, 'jump').every(4, 'rotate')
p6 >> space(P[1,4,6, 3] + (P*(1,2)), lpf=linvar([400,1800],120), oct=[2,3,4], dur=[1/2,1], sus=2).every(2, 'stutter') # geilllll


d1 >> dirt([0,4,2,1], dur=1/2, hpf=linvar([0,4000],8), hpr=P[1,1,0.3].stretch(8))


m = [0,4]# [0,2,[3,5],4]
p1 >> blip(m, dur=PDur(3,8), sus=2, amp=.01)
.every(1, 'offadd', 2)
.every(5, 'stutter', 4, dur=3, oct=6)