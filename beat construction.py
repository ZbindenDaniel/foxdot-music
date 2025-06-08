print(SynthDefs)
print(Clock.bpm)
Clock.bpm =140#120

print(Scale.names())
Scale.default.set('blues')

m = var([(0,3,5),(2,4,6)],[2,4])
p1 >> bass([1,1,1,1,[(1,4),(2,4)],[2,1]], amp = 0.4, dur=PBeat("X X  X X  X X       "),sus=.5,lpf=2200, )

p2 >>
