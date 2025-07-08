print(SynthDefs)

Clock.reset()

Clock.bpm=120

m = [1,2,3]
d = var([1/3,1,2/3],[4/3,4,8/3])


p0 >> blip(m, dur=d, amp=.2,sus=2, pan=linvar([[-1,1],[1,-1]],16),chop=(0,2),lpf=linvar([1500,2000],32), vib=5, oct=(3,6), delay=0).every(32, 'stutter',2)#var([(0,1),(0,3)],[12,4]))#.stop()

p1 >> ambi(m,oct=(3,4),delay=(0,2), amplify=var([1,0],[64,16]), dur=d,amp=.2, lpf=800)#.stop()

g1 >> sawbass(oct=var([5,6,[6,7]],[25,7,4]),amp=.2, dur=var([1.5,.5,1],[[40,4,12],4]), lpf=1200).follow(p0)

e0 >> play(".(--[--]).(xx[xx])", amp=.2)

p2 >> play(".(x.x)O..-(.OO)(.xx)", amp=.2, echo=.25,amplify=var([0,1,0],[16,60,4]))#.stop()

d2 >> play(".-OOO-(.OO)x", amp=.2, echo=.25,amplify=var([1,0],[8,72]))

p3 >> sinepad(m,oct=(4,5,[5,6]),amp=.05,amplify=var([0,1],[48,64]), dur=var([[1.5,1],.5],[12,12]), pan=linvar([[-1,1],[1,-1]],32))

p4 >> sinepad(m,oct=(4,5,[5,6],7),amp=.02,amplify=var([1,0,1],[48,52,12]), dur=var([.25,.5],[2,6]))#, pan=linvar([[-1,1],[1,-1]],32))

dd = PSum(3,10)# + PSum(10,7)
p5 >> sitar(amp=.3,dur=dd, delay=.5, sus=4,room=4, vib=6)

p6 >> play(".-XX..",amp=.3, amplify=var([1,0,1],[48,52,12]))

p7 >> play("..(X[PP])..X..X..X",amplify=var([0,1],[24,24]))#.stop()

p7 >> play("P.(.P)(P.).P(.P)",amplify=var([1,0],[20,12])).every(7, 'stutter')#.stop()

p8 >> play("[XX](.X[XX])", echo=0).stop()

p9 >> play("(w..w)(.(.w).w)(.w.(..w))(w.w(.w.))",amp=.05, amplify=var([1,0],[60,4]), dur=var([.25,.5,1.5],[16,4,4]),rate=(1,2,[2,2,3]), sample=1, sus=1, room=1).every(7, 'stutter')

g2 >> play("OOO.").stop()

g3 >> play("|r(3[32])|(...r)")

def fadeout(p, dur=8):
    p.amp = linvar([p.amp.now(), 0], dur)
    Clock.future(dur, lambda: p.stop())
fadeout(p0,218)
fadeout(p1,120)
fadeout(p2,113)
fadeout(p3,118)
fadeout(p4,124)
fadeout(p5,130)
fadeout(p6,140)
fadeout(p7,140)
#fadeout(p8,155)
fadeout(p9,185)
fadeout(g1,155)


a0 >> play("e..(n.)",amp=.3)

a1 >> varsaw(m,dur=[1,.5,1.5], amp=.1, oct=(3,4))

mm = [1,3,4,0]
a2 >> space(mm, dur=[.25,.25,.25,rest(3.25)], amp=.1)
a3 >> space(mm, dur=[rest(4.25),.25,.25,.25], amp=.1)

p6.stop()
a4 >> play("V(..V)..",amp=.2, sample=2)

d2.stop()

print(SynthDefs)

a2.every(32, 'offadd',2)
a3.every(48, 'offadd',4)

g3.lpf=linvar([2000,1300],56)

a4.stop()

u1 >> donk(amp=.1, dur=[[.5,1],[1.5,1],2])

u3 >> play("Y.", rate=-.8, dur=var([.5,32],[8,[32,8]]),echo=.5,echotime=8, sus=1)

u4 >> spark([0,1,[2,4],[4,[2,6]]],dur=var([1,.5,.25,1.5,.25],[4,6,2,3,3,2,4,12,8]),sus=[.5,.25,[.5,4]], amp=.3, oct=[4,[4,5]], lpf=2800, hpf=300)

###
db = var([1/2,1/2,3/4,1/4],[1,3,2,2,3,1,4,2,3,3,1,3])
a5 >> pads([3,3,4,4],dur=db, slide=.1, oct=5, room=2, lpf=var([800,1200,1600],[4,2,10]), vib=linvar([0,10],8), vibdepth=.05).stop()
# growl isch oke
#a5 >> growl([3,3,4,4],dur=db, slide=.1, oct=5, room=2, lpf=var([800,1200,1600],[4,2,10]), vib=linvar([0,10],8), vibdepth=.05)

a6 >> bug([0,1,2,3],amp=.2, dur=[12,4])

a7 >> fuzz([4,2,0], amp=.4, amplify= linvar([0,1],50), lpf=1200, coarse=var([2,4,6],[3,2,[3,7]]))

a8 >> play("-.-[::]", amp=.6)

a9 >> play("[aa](aaa[aa])", amp=.6, rate=1, sample=var([0,1,3,4,5,6],[1,[1,[1,3]]]), lpf=1300)

