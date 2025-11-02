

p0 >> play("s", dur=[2/3,[rest(2/3),2/3],2/3,2/3,2/3,rest(2/3)], rate=[-1,1], delay=(0,1), sample=0)

p1 >> play("yhy", dur=[rest(8/3),2/3,2/3],echo=(1/3,1,2,2/3), sample=0)

p2 >> play("V", dur=1)

p3 >> jbass(var([[0,0,0,6],2,4],[4]),dur=var([1/3,2/3,1],[[4,3,1]]), lpf=800, oct=(4,5))

p4 >> pluck(([2,4],0), oct=(4,5), dur=var([2/3,1/3,1,2/3],[3,5,8,2,1,1,1,2,3]), delay=0)


