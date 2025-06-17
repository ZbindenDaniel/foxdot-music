Clock.bpm=180

Clock.reset()

print(SynthDefs)

cc = [[0,1],[1,0],[0,1],[1,0],[1,0],[0,1]]
dd = PBeat("X  X    X  X    X  X            ")
p0 >> sitar(0,oct=(5,6,7,[7,8]), dur=2, sus=1,delay=.5, amp=.4, room=2).after(8,'stop')
p1 >> sitar(cc,oct=(5,6,7,[7,8]),delay=8, dur=dd, sus=1, amp=.4,room=2, mix=(.1,.2))

p0 >> play("(.XX.)(..X.).X(...k)O..",delay=12, amp=.3, room=4,echo=var([1/16,0],[4,12]), echotime=4)

d2 >> play("(sS.)", dur=dd, amp=.5)
d4 >> play("(..k).(...k).(k.).(....k).", amp=.3)

b1 >> bass(cc, dur=dd, amp=.3, sus=dd+.5, lpf=1800)

d3 >> play(".(w..)..(.w)..(...w)", echo=.25, echotime=2, amp=.05)

p3 >> keys(amp=.2, chop=2, dur=.5, oct=(4,5,6), pan=linvar([[-1,1],[1,-1]],16)).follow(p1).every(4, 'offadd',3).every(11, 'stutter')

cx =[1,1,0,1,0,1,1,0,1,1,0,1,1,0,1,1,1,0,0,3,0,0,0,1,0,0,3]
g1 >> sitar(cx,oct=(6,5), amp=.2,dur=var([.5,1.5,.5,1.5],[32,16,16,8,4]), sus=g1.dur, echo=var([0,.5],[64,8]), echotime=4).every(13, 'stutter')

g3 >> orient(cx,oct=var([(3,4),(4,5)],16), amp=.3, lpf=1400,dur=var([.5,1.5,.5,2.5],[4,24,16,16,8]), sus=g1.dur).every(13, 'stutter')

g2 >> viola(amp=.3,sus=g1.dur+.5,delay=16, pan=[1,-1]).follow(g1).stop()

d1 >> play("V(.OO)(.O)(.O)V(.VV)(O.[OO])", amp=.2, echo=.0).stop()

def fadeout(p, dur=8):
    p.amp = linvar([p.amp.now(), 0], dur)
    Clock.future(dur, lambda: p.stop())
fadeout(p1,118)
fadeout(d0,120)
fadeout(d2,113)
fadeout(p3,130)
fadeout(b1,140)
fadeout(g1,155)
fadeout(g3,155)
fadeout(g2,125)
fadeout(d1,165)
