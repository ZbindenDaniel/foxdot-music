print(Clock.bpm)

Clock.bpm=140

print(SynthDefs)

print(Player.get_attributes())

dd = var([PDur(4,7),PDur(5,7)],[6/4,2/4])
p1 >> keys(amp=.2,dur=dd,oct=var([(4,5),(4,[5,5,5.5],6),(4,5,[6.5,6])],16), rate=[1,1,[2,1,1,1],[1,2]])

d0 >> play("(..-)(--.)((4(.333)(..22)(...1).(...?)..)..r)(.rr.rr.)",amp=.2, sample=4, vib=linvar([0,4],16), echo=var([0,.125,0],[6,1,1]),echotime=2, lpf=1200)

d1 >> play("y.s.-.(..s).",dur=.25, amp=linvar([0,1.4],32))#.stop()#.after(2, 'stop')

d2 >> play("X(.X(..[XX]))", dur=dd, amp=.4)

p2 >> rave(dur=.25, lpf=1200,rate=[3,2,1], amp=.3,delay=.25 ,pan=linvar([[1,-1],[-1,1]],32)).follow(p1)

d3 >> play("X(XX.)    (.X) ",dur=.25, echo=.125, echotime=2,amp=.05)

g1 >> spark(amp=.5,oct=(3,4,[4,4,5]), echo=dd, chop=linvar([1,4],128),lpf=1800, hpf=800,spin=.5, pan=linvar([[-1,1],[1,-1]],32))#.stop()


def fadeout(p, dur=8):
    p.amp = linvar([p.amp.now(), 0], dur)
    Clock.future(dur, lambda: p.stop())
fadeout(p1,118)
fadeout(d0,120)
fadeout(d1,113)
#fadeout(d2,118)
fadeout(p2,124)
fadeout(d3,130)
fadeout(g1,140)

print(SynthDefs)

print(Player.get_attributes())

cc = [0,1,0,0,1,0,0,0,1,1,0,1,0,1,2,3,4,3,2,1]
c1 >> play(".(.-z).-", lpf=1200, sample=[1,2,2,1,1], amp=.3)

c2 >> sawbass(cc,oct=(4,[5,[6,7]]),dur=var([0.5,1.5,.5],[8,16]), amp=.1)
