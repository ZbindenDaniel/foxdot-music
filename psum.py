
print(SynthDefs)


m = [1,2,3]
d = var([1/3,1,2/3],[4/3,4,8/3])
p1 >> ambi(m,oct=(3,4),delay=(0,2), amplify=var([1,0],[64,16]), dur=d,amp=.2, lpf=800)

p2 >> play(".(x.x)O..-(.OO)(.xx)", amp=.2, echo=.25,amplify=var([0,1,0],[16,60,4]))

d2 >> play(".-OOO-(.OO)x", amp=.2, echo=.25,amplify=var([1,0],[16,64]))

p3 >> sinepad(m,oct=(4,5,[5,6]),amp=.5,amplify=var([0,1],[48,64]), dur=var([[1.5,1],.5],[12,12]), pan=linvar([[-1,1],[1,-1]],32))

p4 >> sinepad(m,oct=(4,5,[5,6],7),amp=.2,amplify=var([1,0,1],[48,52,12]), dur=var([.25,.5],[2,6]))#, pan=linvar([[-1,1],[1,-1]],32))

dd = PSum(3,10) + [1,1,1,.5,.5]# + PSum(10,7)
p5 >> sitar(amp=.3,dur=dd, delay=.5, sus=4,room=4, vib=6)
