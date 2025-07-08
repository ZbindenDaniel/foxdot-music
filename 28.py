Clock.bpm = 80

p = [1/4,1/4,1/4,3/4,3/4, 1.75]
print(sum(p))

p0 >> bass(amp=.4, lfg=1200, dur=p ,sus=1.75, oct=(4,5), echo=4, room=4, mix=.2)

#g = var([8,3,6],[12,1,1, 1,1,4, 2,1,5])
p1 >> play("[rr].", amp=.2,rate=1.5, room=2, mix=.2, echo=1/4, sample=8)

a = var([1/2,1/4,3/4],[24,4,8,6,1,24])
p2 >> play("[PP]jk.mm..", amp=.2, lpf=400,dur=a,)

p3 >> play(".-.[--]", amp=.8, rate=1.2, amplify=var([1,0],[8,8,16,4]), dur=var([1/2,1/4],[20,4])).every(16, 'stutter')

p4 >> klank(amp=.2, coarse=1, chop=var([0,4,8,16],[24,8,8,8]))

p5 >> donk([2,2,4,4],amp=.05, dur=var([1/2,1/4,3/4],[48,4,12]), vib=2, slide=var([0,.5,1],40))#.never('offadd')#.every(24, 'offadd',2)

d = var([3/4,16,1/2],[24,16,8])
p6 >> sawbass(amp=.2, dur=d, room=3, echo=.5, echotime=16)

p7 >> sitar(var([[0,1],[1,0],[3,6],4],[4,4,1,1,1,1,4,2,2]), amp=.3, dur=1/4,sus=1, lpf=1000, oct=(4,5)).every(16, 'offadd',2)

p8 >> play(".V", amp=.3, sample=0)

p9 >> play("((P.).(.P).P)(.[PP].P)(.P[PP].)(P..P)", amp=.4, sample=P[:8], echo=1/8,dur=1/2, room=2, mix=.1, lpf=1000)

print(SynthDefs)
