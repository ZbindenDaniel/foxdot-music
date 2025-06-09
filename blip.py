
print(SynthDefs)

Clock.reset()


m = [1,2,3]
d = var([1/3,1,2/3],[4/3,4,8/3])


p0 >> blip(m, dur=d, amp=.2, pan=linvar([[-1,1],[1,-1]],16),chop=(0,2),lpf=linvar([1500,2000],32), vib=5, oct=(3,6), delay=0)#var([(0,1),(0,3)],[12,4]))#.stop()

p1 >> ambi(m,oct=(3,4),delay=(0,2), amplify=var([1,0],[64,16]), dur=d,amp=.02, lpf=800)#.stop()

p2 >> play(".(x.x)O..-(.OO)(.xx)", amp=1, echo=.25,amplify=var([0,1,0],[16,60,4]))

d2 >> play(".-OOO-(.OO)x", amp=.2, echo=.25,amplify=var([1,0],[16,64]))

p3 >> sinepad(m,oct=(4,5,[5,6]),amp=.05,amplify=var([0,1],[48,64]), dur=var([[1.5,1],.5],[12,12]), pan=linvar([[-1,1],[1,-1]],32))

p4 >> sinepad(m,oct=(4,5,[5,6],7),amp=.02,amplify=var([1,0,1],[48,52,12]), dur=var([.25,.5],[2,6]))#, pan=linvar([[-1,1],[1,-1]],32))

dd = PSum(3,10) + [1,1,1,.5,.5]# + PSum(10,7)
p5 >> sitar(amp=.3,dur=dd, delay=.5, sus=4,room=4, vib=6)

p6 >> play(".-XX..",amp=.3, amplify=var([1,0,1],[48,52,12]))

p7 >> play("..(X[PP])..X..X..X",amplify=var([0,1],[24,24])).stop()

p7 >> play("P.(.P)(P.).P(.P)",amplify=var([1,0],[20,12])).every(7, 'stutter')#.stop()

p8 >> play("[XX](.X[XX])", echo=0).stop()

p9 >> play("(w..w)(.(.w).w)(.w.(..w))(w.w(.w.))",amp=.3, amplify=var([1,0],[60,4]), dur=var([.25,.5,1.5],[16,4,4]),rate=(1,2,[2,2,3]), sample=1, sus=1, room=1).every(7, 'stutter')

g1 >> soprano(oct=5,amp=.4).follow(p1)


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


p0 >> play("e..(n.)",amp=.3)

a1 >> varsaw(m,dur=[1,.5,1.5], amp=.1, oct=(3,4))

mm = [1,3,4,0]
a2 >> space(mm, dur=[.25,.25,.25,rest(3.25)], amp=.1)

a3 >> space(mm, dur=[rest(4.25),.25,.25,.25], amp=.1)

p6.stop()
a4 >> play("V(..V)..",amp=.2, sample=2)



