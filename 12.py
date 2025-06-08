



m = [0,2,3,4]
ry = PDur([2,1,1,4],[2,4,[6,8]])
p1 >> pluck(m, dur=ry, oct=(4,3), shape=[.5,.3], slide=[.2,.4], amp=linvar([0,1.5], 120))

p2 >> space(dur=[1/2,2], chop=4).follow(p1)

d1 >> play("...-.-.-")

d2 >> play(".P......", delay=8, echo)#.every(7, 'jump')

d2 >> play("...X..X.", delay=8)

d3 >> play("G.G.", delay=16, echo=[0,0.3], amp=linvar([.2,.8],32))

d4 >> play("pP..p.", delay=24, echo=.0, chop=2)

d5 >> play("..[ww].ww..").every(4, 'jump')
