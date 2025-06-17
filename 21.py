
d = [1/4,1/4,1/4,1, 1/2,1/4,1/2,1/2,1/2,1/2, 1/4,1/4, 1/2, 1/4,1/4,1/4,1/4,1/2,1]
print(sum(d))
p1 >> pluck(dur = d, amp=.3,room=linvar([0,2],32), mix=.4, lpf=1200, pan=linvar([-1,1],72))

p0 >> play("(.PP)(.P)(PP..)(P.)(P.PP.)(.P)(PP.)(.PP)", amp=.4, dur=.25,sample=[2,2,2,2,1,1,1,1,1,2,1,2,1,2], lpf=1300, echo=1, echotime=4, room=2)

p3 >> ambi([0,1,2,3,4],dur=8, amp=.2, rate=(1/4,1/2,1), lpf=1800)

p5 >> play(".-.-", amp=.3)

p6 >> play("(.V).(X[XX]).", amp=.3, dur=.5, delay=0)

print(SynthDefs)

p7 >> donk( amp=.3, dur=[1.5,.5], rate=(1,2,3),echo=2,echotime=4, room=3, delay=.5)

p8 >> donk( amp=.3, dur=1, rate=1/2,echo=.5,echotime=4, room=3, delay=.5, lpf=1200)

p9 >> play("-(V[VV])",amp=.2,lpf=800)

a1 >> blip([0,1,2,3,4],dur=var([.5],[12,4]), amp=.5).every(7, 'stutter').every(5, 'stutter')

a2 >> dub(amp=.2, dur=[.5,1.5,.5,.5,1], oct=[5.5,6], vib=linvar([0,5],16), vibdepth=1/16, lpf=1200)


a2.solo()
