

a0 >> blip([0,1,2,3],oct=4, dur=4,sus=2, formant=.4,delay=4/3,lpf=2000 )

a1 >> blip(delay=1,sus=2, dur=4,formant=.5,lpf=1600,blur=.2).follow(a0)

a2 >> blip([0,1],delay=1,sus=1, dur=4/3,formant=[.8,1],lpf=1200,blur=.8).follow(a0)

a3 >> blip([0,1,2], delay=1,sus=1, dur=5/3,formant=[.2,.1],lpf=800,blur=.8).follow(a0)

a4 >> blip([3,2], delay=1/6,sus=1, dur=var([2/3,8],[6,2,6,18]),formant=0,lpf=600,blur=.8).follow(a0)

a4 >> play("v", dur=2/3)

print(SynthDefs)

print(Player.get_attributes())

