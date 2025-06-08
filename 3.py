Clock.bpm = 360
d1 >> play("- - - - - - - - ")
d2 >> play("o.......o.......")
d3 >> play("....x.........x.")


a = var([8,6,5,7],[1,3])
p1 >> space(a)

p2 >>  play("?",dur=16, amp=[1,0.5], echo=1, echotime=8, room=1)

p2.stop()

b1 >> play("--- ")

b3 >> dub([1,3,3,2], amp=[1,0.5,1, 0], dur=[1/4,1/2,1/4], room=linvar([0,1],64))


b3.stop()

p3 >> play("G [GG]   vv ", lpf=4400, hpf=1500, amp=linvar([0,1.3,0], 128)

d1 >> prophet()

d = var(["gggg", "G"])
d2 >> play(d, dur=8)
d2.stop()

d1 >> play("G",dur=[1,1/2,1/4,1])



b = var([1,3],[1,2.5,3.5,2])
p2 >> pads(b, dur=[.5,1,2, .5])
