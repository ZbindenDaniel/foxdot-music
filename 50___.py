Scale.default='minor'
Clock.bpm=180

p1 >> zap([1,2,4],oct=4.5, dur=[1,1,1,rest(5)], echo=.5, echotime=8,amplify=linvar([0,1],[64]),pan=sinvar([1,-1],[24]))#var([1,1,1,4],[3]))

p2 >> play("x", dur=var([2,.5,1.5],[17,4,11]),delay=1, sample=2, lpf=1200, room=2)

p3 >> play("w.(.w)w", dur=(2), delay=(0,[1,1.5,1]), sample=0, rate=.4, echo=[0,0,[0,.5]], lpf=1000, amplify=var([0,1],[1,7,1,7,4,60]))

p4 >> sawbass([1,2,4], oct=4.5, dur=[1,rest(1),.5,.5,1], sus=[1,.5], coarse=0, chop=0, formant=3, echo=var([0,.5],[12,4]), echotime=8, amplify=linvar([1,0],[32]), lpf=800)

p5 >> play("V", dur=2, pan=[1,-1])

p6 >> play("P", dur=[.5,rest(3),.5], delay=2.5, sample=4, echo=var([0,.5],[14,2]), echotime=[4,8])

p7 >> pulse([2,4,1],dur=var([1,rest(1), rest(1),1],[[2,4]]), amp=.4, chop=linvar([0,8],[24,16,32]), oct=4.5).stop()

p8 >>
 
print(SynthDefs)
