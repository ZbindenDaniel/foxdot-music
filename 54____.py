b=PSum(4,[17,8,15,16])
a0 >> bass(dur=b,lpf=1100, room=2,amp=.7)

m = P[1,1,1,2,2,rest(3),1,rest(2),1,[rest(1),rest(8)],1,2,rest(2),1,1]/4
print(sum(m))
y0 >> zap(oct=4,dur=(m,4), sus=2)

y1 >> play("x",dur=2, sample=4, echo=var([0,.5],[8,1,[1,8],2,2,[2,2,4]]), echotime=2)

y2 >> space(P[1,3,2,4]/4,oct=4,dur=m*P[1],echo=.5, echotime=2,delay=4)

y3 >>
