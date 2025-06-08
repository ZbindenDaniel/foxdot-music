print(SynthDefs)

print(Player.get_attributes())

m = [1,2,4,2]
d = [1/3,1/3,1/3,1/3,1/3,rest(1/3)]
p1 >> sinepad(m, dur=d,amp=.3, lpf=1800,room=1).every(6, 'stutter',2)#.every(4, 'offadd', 1)

dd=[rest(2),1/6,1/3,1/6,1/3,1/3,1/6,1/6,rest(1/3),rest(2)]
d1 >> play("f",dur=d+dd,amp=.3, lpf=1800,room=1, delay=0, echo=1/3, echotime=4)

d2 >> play("-", dur=[1/3,rest(2/3)], amp=.3, lpf=1800,room=1,echo=1/6)

p2 >> klank(m, dur=1,chop=3, amp=linvar([0,.4],16), lpf=1200,room=5, pan=[1,-1]).every(3, 'offadd',2).every(9, 'offadd',1)

b2 >> sawbass(degree=p1.degree+[1,3], formant=linvar([1,6],32), spin=2, amp=.1, lpf=800,room=6,echo=1/6)#.follow(p1)








