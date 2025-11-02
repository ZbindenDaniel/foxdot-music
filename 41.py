p0 >> play("-", dur=3.5, echo=.125, echotime=2.5)
a0 >> play("~",amp=.8, dur=2)

p1 >> play("s",sus=1/4, dur=[.5,[1.5,1.5,2.5]], echo=3/4, oct=4,amplify=linvar([1,0],32) ).every([4,2], 'stutter',2)

d = [[1,2,1],[1,2],1]
p2 >> play("g", dur=[1,[.5,1,[4,12]],[[4,4,8],1,1.5]],rate=var([.5,.4,.25],d),echo=[1,0,1], echotime=4, amp=.6, formant=linvar([0,.3],64), sample=0)#=var([0,.1,0,.2,.0],[32,16,64,8,16]))

p3 >> play("V", dur=2, rate=1, sample=0)

#p4 >> play("d", dur=var([2.5,1],[4,2,8]), echo=(.25,1.5), echotime=2.5, delay=.5, sample=1, amp=.8)

p5 >> play("M", dur=[1.5,.5,2,1,1,2], sample=0, rate=[.7,.5,.3], echo=[1.25,0,1.25], room=4)

p6 >> play("--[--]-", dur=.5, amp=1.2)

p7 >> blip(amp=2, dur=[1,1,[4,2],[2,4]], bend=-.3,sus=4).stop()

p8 >> audioin(channel=2, amplify=10, delay=0, dur=8, mix=0, vib=0, room=0).stop()

p9 >> loop("")

h1 >> loop("blazin-horn", dur=1, pos=0.9,rate=.5, mix=.2).stop()


print(SynthDefs)



