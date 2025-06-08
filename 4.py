Clock.bpm = 360

d1 >> play("- - - - - - [----] - ")
d2 >> play("o.......o.......")
d3 >> play("....x.........x.")

c= var([8,6,7,5],[.5,3.5,2,1.5])

a = var([8,6,5,7],[1,4.5])
p1 >> space(c, oct=3, amp=linvar([1,0], 180), chop=linvar([0,1],240))

p2 >> bass(c, oct=4).follow(p1) 

d = var([6,4,3,5],[16,32])
d4 >> prophet(c, amp=linvar([0,1,1],180), chop=linvar([1,2,4], 256))

p3 >>  play("? --",dur=180, amp=[1,0.5], echo=1, echotime=8, room=1)

d2 >> gong(a, echo=linvar([0,0.4],180), echotime=32, amp=0.2, lpf=2000)

p2.stop()

b1 >> play("--G--G - -",dur=60, room=linvar([0,1],180))

b1.stop()

b3 >> dub([1,3,3,2], amp=[1,0.5,1, 0], dur=[1/4,1/2,1/4], room=linvar([0,1],64))

b3.stop()

p3 >> play("G [GG]   vv ", lpf=4400, hpf=1500, amp=linvar([0,1.3,0], 128))

d1 >> prophet()

d = var(["gggg", "G"])
d2 >> play(d, dur=8)
d2.stop()

d1 >> play("G",dur=[1,1/2,1/4,1])



b = var([1,3],[1,2.5,3.5,2])
p2 >> pads(b, dur=[.5,1,2, .5])
