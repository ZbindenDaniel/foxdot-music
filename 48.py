
a= [1/3, 1/3, 4/3,1,5]
a0 >> bass(0,oct=(4,[5,5,6]),dur=a, lpf=800, room=2, sus=a, chop=var([0,[2,4]],[15,1,5,[3,11]]))

a4 >> play("o", dur=[[1,3],[1,1,2]], echo=1.5,echotime=4, sample=[1,3])

a2 >> play("..-")

a7 >> play("X", dur=1, room=4, )

dd = var([1/3,2,1/3,1],[[16,[8,8],[4,4,12],4]])
a5 >> pluck([0,1,3,2],oct=4,dur=dd, echo=(1/3,2/3), echotime=2, sus=dd).stop()

a6 >> play("s", dur=[a,2], delay=1, rate=.4)

a1 >> bass([1,2],oct=4,dur=2, lpf=1200, room=0, delay=1/2).stop()



a3 >> saw(dur=[1,2,1,3,1], sus=[1,2,1,3,1], chop=4, delay=1/3)


