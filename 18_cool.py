print(Player.get_attributes())

p1 >> play("mP", dur =PDur(7,8), echo=var([0,0,0.75,0],16), tremolo=linvar([0,1],32), swell=var([0,.25],[40,8]) ).stop()

p3 >> play("..XX", dur =PDur(7,8), amp=.3).stop()
 
c = [4,5,6,3,0]
d = P[2,1,1,2,rest(2)]
p4 >> space(c,dur=d,oct=(4,3,5), sus=2.5, amp=.1).every([1,2,3,4], 'stutter',3)#.stop()

p5 >>  (dur=.5, amp=.2).follow(p4)


## dada
m = [1,3,4,5,1,3,4,3]
d = P[1,1,1,1,1,1,1,1]*4
p1 >> swell(m, dur=d, sus=3, echo=2, echotime=8, room=1,mix=.3,lpf=expvar([800,1400],120), amp=linvar([0.1,.8],180)).every(8, 'stutter',2)

t = P[(6,4,3),(5,3,2)]
d = [.5,.5,2,rest(5)]
p2 >> pluck(t,dur=d, oct=4, echo=[0,[0.25,.5]],echotime=[4,8], amp=expvar([.2,.6],240)).every(3, 'jump')

d1 >> play("n-", dur=PDur(3,4))

d2 >> play("X.X.", dur=PDur(5,8))

d2 >> play("-..[--]")#.stop()

d4 >> play(".X..")#.every(3, 'jump').every(4, 'stutter')#.stop()

m = [4,5,6,7,8,7,6,5]
p3 >> space(m, dur=.25, amp=linvar([0,.6],180), chop=linvar([0,3],360), lpf=1000, cutoff=800)

m1 >> karp([1,2,3],amp=.6,dur=.25, echo=.5)

Scale.default = 'majorPentatonic'

print(SynthDefs)


## crazyyyy
Clock.bpm=100

m = [1,1,1,1,3,3,3,3]
p1 >> snick(m, dur=1, amp=.4).every(4, 'stutter',var([2,4]))

p2 >> star(dur=4, sus=4, echo=16, echotime=8, amp=.2,room=1, mix=.1).follow(p1)

p3 >> squish(dur=[2,4], echo=2, echotime=4, room=1, delay=[0,2], sus=2, amp=.2)

p3 >> squish(dur=.5, echo=2, echotime=4, room=1, delay=0, sus=2, amp=.3)

m = [[0,2],3,5]
p1 >> ripple(m, dur=4,chop=6, amp=linvar([.1,.7],64))

b1 >> scatter(dur=0.5, amp=[0,1], mix=.4, lpf=1200).follow(p1).every(3, 'offadd',2)

m = P[4,3,2,1]
p2 >> dbass(m,oct=4, dur=PDur(1,4),amp=linvar([0,.3],360))

d1 >> play("X.")#.stop()

# ultraaa

d1 >> play(".-.[-n].-.[n-]")#.stop()

d1 >> play(".-.-")

d2 >> play("..X...X.")#.stop()

d2 >> play("X.X.X.X.").every(16, 'stutter',3)#.stop()

d3 >> play(".w.w.[ww]..", amp=.2)#.stop()
d4 >> play("{lLlL..!}....LT..", sample=P[:8], amp=linvar([0,.3],240)).after(16,'stop')#.stop()

m = [4,5,6,6,5,4,0]
d = [1,1,1.5,0.5,.5,.5,rest(3)]
p1 >> donk(m, dur=d, amp=linvar([1.2,0],240))#.stop()

p2 >> marimba(dur=0.25, amp=linvar([0,1.2],240)).follow(p1)#.stop()

m = [0,3,4]
p3 >> sinepad(m, dur=PDur(7,8), amp=expvar([0.3,.6],120), room=2)#.stop()

p4 >> gong(delay=0.0,dur=var([.25,.5,1],[16,16,8]), amp=.2).follow(p3)#.stop()

b1 >> sawbass(amp=var([.2,0],[16,8]),dur=var([1,1,0.5],8), echo=2, echotime=16).follow(p2)#.stop()


## noooice
m = [0,4,3,6]
p1 >> sinepad(m, sus=4,dur=2,oct=5, lpf=[900,1100,1300], hpf=linvar([900,1400],64),amp=[.4,.4,.6], mix=.7,room=1.5)

b1 >> sawbass(dur=P[1,rest(2),[1,rest(1)]], chop=var([2,4,6,8],[16]), amp=linvar([0.1,.4],180, room=1, echo=2,echotime=8)).follow(p1)

b = [0,2,-1,4]
b2 >> jbass(b, dur=1, chop=4, room=1,mix=.1, lpf=600, hpf=linvar([600,1300],280), amp=linvar([.2,.6],180))

b3 >> bell((0,2),oct=3,dur=PDur(5,12), room=2, mix=.2,amp=linvar([0.01,.08],240)).every(9, 'offadd',.5).stop()

d1 >> play(".n.-",dur=PDur(4,8), amp=.4)#.stop()

d5 >> play(".s")

d2 >> play("X.", amp=var([.4,0],[24,8])).every(8, 'stutter',2)#.stop()

d4 >> play("h.", amp=var([0,0.8],[24,8])).every(8, 'stutter',2).stop()

d3 >> play("Xx", amp=linvar([0,.7],360))#.stop()

m = P[0,1]+var([0,1,2],[16,16,16])
p2 >> pads(m, dur=.25, amp=.0, delay=.25, mix=.4, room=3, lpf=[600,800,600,1000]).every(4, 'offadd',3)#.stop()

p3 >> zap(amp=linvar([0.1,.3], 240), room=1,echo=.5,echotime=linvar([0,8],360), sus=4, dur=[.25,.5,.5]).follow(p2)

b1.solo()
