
p0 >> space([0,3,2,1],amp=.5, rate=1,slide=-.4, oct=4, dur=var([1/6,1/3],[1,2,3,4,2]))

p1 >> zap(slide=-4, dur=1)

p2 >> quin(rate=.1, dur=8, amp=.1)

p3 >> play("g", dur=2/3, delay=3)

p4 >> play("s", dur=1/2, delay=1/3)

p5 >> play("x", dur=[1,1,1,1/3], delay=1/2)

p6 >> play("(Y.)(.Y.)(.YY.Y)(..Y.)",dur=1/6,amp=.5, rate=linvar([.4,.6],[24,4]), echo=4/3,echotime=2/3)#.stop()

p7 >> play(".|x1|.|x2|",dur=1/3,amp=linvar([.8,1.4],2), rate=linvar([.4,1.6],16), echo=1/16, lpf=var([800,1400,1000,1200],24))
 
print(SynthDefs)
