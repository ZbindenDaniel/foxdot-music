
d0 >> play("[--].-.")

d1 >> play("w", dur=[1/4,1/4,1,1,2,1.5,.5,2], sample=[0,1,[0,0,1]])

#d2 >> lazer([1,1.5,2.5,4],dur=1/4,root=0, chop=0).stop()

d3 >> space([[2,2,2,4.5,2,4.5],3.5],dur=[2,6], chop=4)

d4 >> blip([2.5,4.5,4.5,2.5],dur=[1/2,1.5,1/4,1.75,.75,1/4,3])

d5 >> play("X", dur=[2,.5,.5,1], sample=3)

d6 >> play("w", dur=[4,4,4,3.75,.25],delay=.5, sample=2, rate=.8)

d7 >> play("Q", dur=[1,1,1.5,.5,.5,.5,.5,1.5,1], sample=2, rate=var([1,.9,.8,1],[16,3,9,4]), amp=.6)

print(SynthDefs)
