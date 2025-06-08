p1 >> pluck([2,3,5,6], dur=2, room=1, echo=0.15, chop=8) #+ (P*(8,.5))

p1 >> pluck([2,3,5,6], dur=4/2, room=0.6, mix=1, echo=0.4, sus=[2,1/2], blur=2)# + (P*(8,.5))

p2 >> dirt(hpf=[1600,2000, 2400, 2800], chop=320)#, amp=[1,0], [4,28])

p3.reset()

p2 >> play("w", amp=0.8, echo=0.8, dur=2, echotime=4, sample=5)

#p1 >> pluck([1,[2,3,4,5],4,[2,3,4,5],5,[2,3,4,5],2], dur=[4,1] )

p1 >> pluck([1,[2,3,4,5],4,5,2], dur=4 )

p3 >> pluck([2,3,4,5], dur=.5 , lpf=18000,  )

p4 >> pluck([0,1,2,3], dur=[1/4,3/ 4], sus=1, vib=4)

p1 >> play("e", dur=[5/4, 3/4], chop=16, echo=[0.01,0.02, 0.03])

p2 >> play("z", dur=[6/4,1], echo=0.0, sample=6)


p3 >> play("g",  dur=[2/7, 1/7,3/7], amp=[1,0])


print(Clock.bpm)
Clock.bpm = 140

p1 >> play("xp", dur=1) + (P*(3, 4))

p2 >> play("j", dur=[1/2,[1,2]], chop=0, echo=0.0, )

p3 >> play("[B   ]", dur=1/2)
