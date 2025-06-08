
Clock.bpm = 180

Scale.default = Scale.dorian
Root.default = 2

b1 >> play(".-.-.-.-")
b2 >> play(".X...X..").every(8, 'jump')
b3 >> play("...k...m", sample=2)

p1 >> pluck(P[0, 2, 4, 5] * P[1, 2, 1], dur=0.5, scale=Scale.minor, room=1, mix=0.3)

p = [4,3,2,[0,0]]
p1 >> prophet(p,amp=0.2, dur=2, chop=3, oct=5, delay=1/2, room=1, echo=.2, echotime=3/4)

d = p + (P*(1,3))
p2 >> squish(d, dur=4, amp=linvar([0,.6],640), hpf=3400)#.every(6, "stutter", dur=3, n=4)

Clock.clear()

p2 >> play("!", dur=8).every(8, 'stop')

p3 >> sinepad(P[0, 4, 2] + P*(0, 2, -1), dur=1, echo=0.6, echotime=6, room=1, mix=0.4)

print(SynthDefs)

p2 >> dbass(P[0, 0, 2, -1], dur=1, amp=0.8, cutoff=500, slide=0.1) ## geil


Scale.default = Scale.minor
Root.default = 0
p1 >> pluck(P[0, 2, 4, 5] * P[1, 2, 1], dur=0.5, room=1, mix=0.3)
p2 >> dbass(P[0, 2, 3, 0] + var([0, 2], 8), dur=1, amp=0.8, cutoff=600)
p3 >> sinepad(P[0, 4, 2] + P*(0, 2, -1), dur=1, echo=0.6, echotime=6, room=1, mix=0.4)


p1 >> play("{~,.,.}",dur=1/16)

p1 >> noise(dur=3, hpf=3000)
 
v2 >> play("....", dur=1/8, amp=PRand(0.02, 0.08)).every(16, "shuffle")


p = P[(1,3,[4,5,7]), (0,2), (3,0), (0,9)]
p3 >> pluck(p, lpf=linvar([100,1500,500],120)).every(8, 'reverse').every(6, "stutter", cycle=8)
p4 >> growl(p, dur=.5, echo=[0,1,0], sus=0.5).follow(p3)
p5 >> space(p, amp=[[.4,0,.4],[.4,0],[0,.4]],  sus=1.5)

b1 >> sawbass(p, amp=.3, room=1.2, sus=3, chop=0).stop()

b1 >> play("...x.X").every(4, 'jump')
b2 >> play(".o.{o,.}", sample=3, amp=.2)
b3 >> play("-")
b4 >> play(".{l,.,.}.")


b2 >> jbass([3,4,5,8]+(P*[2,[1,0]]),dur=1, oct=4)

.every(4,'stutter', cycle=8)

p1 >> play(".:.X", sample=7, lpf=2200, amp=linvar([0.1,1],360), dur=1/2).every(8, 'jump')

p2 >> play(" [-----]  ", amp=.2)
