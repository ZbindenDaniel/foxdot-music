y0 >> play("B", rate=[.6,.8,.4,.4], formant=2, dur=[1.75,.25], chop=4,coarse=0, sus=2, echo=var([.5,0],[2,3,4,4,5,4,6,2]), echotime=2)

y1 >> play("i", dur=2, rate=3, delay=[1,1,1,[1,1,(1,1.5)]], echo=.25, echotime=[2,2,2,6],lpf=1600)

m=P[(1.5,2),(.75,1),(.75,1)]
y2 >> sawbass([0,4],oct=[5,5.5,4.5],dur=var([[1],m],[2,2,6,2,4,4]),lpf=600, hpf=linvar([0,100],[12]), amp=.3)

y3 >> play("x", dur=[[1,rest(1)],[1,rest(1)],1.5,.5], delay=.5, room=3, sample=3)


