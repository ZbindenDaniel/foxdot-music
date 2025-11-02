
p0 >> bass(dur=([3,1/3,1/3,1/3],4/3), lpf=400,pan=linvar([0,1],[128,4,4,4,4]))

p1 >> play("x", sample=0, dur=[(1,.5),1,1,.5], delay=3/3 ,room=4, lpf=500, rate=linvar([1,.1],[128]))

a0 >> play("x",dur=1, delay=1/3)

a1 >> play("x",dur=2,delay=2/3)

p2 >> play("w", dur=[2], rate=.3, delay=[(4,4/3),4/3,4/3,[4/3,(4/3,2/3)]], echo=var([0,2/3],[12,4]), echotime=4, pan=[-1,1,1,-1,1])

p3 >> play("P", dur=4, delay=2, echo=[[0,1],[0,0,1/3],0,1/3], echotime=8, pan=[-1,1])

p4 >> saw(dur=2,chop=var([[3,6],[6,6,6,3],[6,3,12,3]],[4,1.5,2.5,3.5,3.5,1,8,4,4]), pan=[1,-1], delay=1/3)

p5 >> 
