var.chords = var([5,3,1,7],[8,4,[4,16]])

print(SynthDefs)

print(Player.get_attributes())

Clock.reset()

d1 >> play("-....v..").every(6, 'stutter',2)

d2 >> play("-...[-V]...",amp=.3).every(6, 'stutter',2)

d3 >> play("(.v.v.v.{.q}.{.q})..(vay)", amp=linvar([0,0.6,.3,],64), lpf=600, slide=.1, shape=.02)#=var([2,1],1),)

d4 >> play("...P..P.", sample=var([[6,4]],21),amp=var([.5,0],7), delay=var([0,0],3), echo=var([0,.125],5), echotime=2)#.stop()#var(P[:8],8))

g2 >> donk(var.chords,dur=PSum(7,4),amp=linvar([0,.4,.8,.4],128), echo=0, echotime=.125).every(17, 'offadd',1)#.never('jump')

g3 >> glass(amp=.2).follow(g2)

s1 >> bell(var.chords + (0,2), amp=.05, dur=.5, lpf=1200).every(4, 'offadd',[1,-1,2]).every(6, 'stutter',3)#.stop()

p1 >> sinepad(var.chords, dur=2,chop=0, amp=.7, pan=[-1,1])#.stop()

d6 >> play("..ss..s..[ss]",amp=.4, sample=6,echo=var([0.25,0,.25],7),echotime=linvar([1,4,0],32), pan=linvar([[1,-1],[-1,1]],64)).every(2, 'stutter',2)

fadeout(s1,118)
fadeout(d4,120)
fadeout(d6,113)
fadeout(g3,118)
fadeout(d2,124)
fadeout(d3,130)
fadeout(p1,140)
fadeout(g2,140)
fadeout(d1,155)


def fadeout(p, dur=8):
    p.amp = linvar([p.amp.now(), 0], dur)
    Clock.future(dur, lambda: p.stop())






var.chords = var([5,3,[7,1],[1,7]],[8,4,[4,16]])

print(SynthDefs)

y1 >> sinepad(var.chords, dur=2,chop=0, amp=.5, pan=[-1,1])

a1 >> play("e.-.", dur=PSum(3,4), amp=.4)

s1 >> pasha(var.chords + (0,2), amp=.5, dur=.5, lpf=1200).every(4, 'offadd',[-2,-1]).every(13, 'stutter',2).stop()
w1 >> scatter(dur=1, pan=linvar([[-1,1],[1,-1]],16)).follow(s1).stop()
q1 >> charm(degree=w1.degree, chop=0, rate=4, amp=.4).stop()

a2 >> play("     X X  X X  X X  ",delay=0)

p1 >> bass([1,1,1,1,[1,2],[2,1]], sus=2, amp = 0.4, dur=PBeat("     X X  X X  X X  "),lpf=2200, )


