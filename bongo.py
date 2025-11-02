m = P[2/3,1/3,2/3,1,4/3,[1,2]]
p0 >> play("k", dur=(m,2), rate=var([.4,.2,.6],[3,8,5]), lpf=1400)

p1 >> play("V", dur=(2,3), rate=var([1,.6,1,.8],[16,5,11,32])).stop()

p2 >> play("l", dur=[5/3, 1/3], sample=2, echo=2/3, echotime=3, room=2, pan=[1,-1,1,1,-1,-1], amplify=linvar([1,0],128))

n=P[1,rest(1/2),.5,1,rest(.5),.5, 1,rest(.5),.5,.5,.5,1]
print(sum(n))
p3 >> bass([0,0,0,[0,0,2]],dur=n, sus=n+.5, room=2, rate=linvar([1,.5],[64]), lpf=800, vib=.0, oct=5).stop()

p4 >> play("X", dur=var([1,2,[2/3,2/3],1/3],[[12,28],[3,4],[4,5],[4]]), sample=2, room=2)

p5 >> play("x", dur=8, echo=(1/3,1), echotime=8)

p6 >> play("g", dur=[[3,1,5],[5,1]], echo=2/3, echotime=4, sample=[0,1,1], amplify=var([1,0],[8,8,32,4,12,128]))

p7 >> sitar(([2,5,0],3), dur=[1/3,2/3], chop=0)
