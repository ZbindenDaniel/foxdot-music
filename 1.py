Scale.default='minor'
Clock.help
p1 >> pluck([0, 2, 4, 5])

#schomal güet

p1 >> pads(dur=8, room=1, coarse=16, chop=160) + (P*(0,4,4.5,0.5))

p1 >> pads(dur=8, room=1, chop=320) + (P*(0.5,4.5))

p1 >> pads(dur=16, coars=16, room=1, chop=32) + (P*(0,4, 4.5, 0.5))

b1 >> bass([0,0.5], oct=4, dur=2)


p2 >> play("[ii]i{oo,o}", amp=linvar([0,1],[2,0]))

p2 >> play("[ii]i{oo,o}",chop=8, coarse=16, amp=linvar([0,1],[2,0]), bits=4, rate=3, )

p3 >> play("bg  gb  ", coarse=16, chop=32)
