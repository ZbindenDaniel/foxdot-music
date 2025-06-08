
# To see all attributes:
print(Player.get_attributes())

# You can see what effects are available by evaluating
print(FxList)

p1 >> pluck(fmod=0)#linvar([0,12],48))

p1 >> pluck(vib=0, vibdepth=0, echo=0)#var([.5,.75],[2,4,2]))

p1 >> pluck(slide=0,slidedelay=[PDur(0,8)], sus=0)

p2 >> pluck(glide=0, glidedelay=0)

p2 >> pluck(tremolo=0)

p2 >> pluck([1,2,3],formant=0)#linvar(P[:8],4))

p2 >> pluck([1,2,3],shape=0)#linvar(P[:8],4))

p2 >> pluck([1,2,3],drive=[0,1], vib=[12,0], vibdepth=0, echo=0, sus=3, room=4, fmod=6, lpf=800, hpf=3000)#linvar(P[:8],4))

d1 >> play(".{.p.}.X")

d2 >> play("klo...")

m =[0,3]
b1 >> sawbass(m, dur=PDur(1,6), fmod=0, tremolo=6, coarse=3, amp=.2)

b2 >> dirt(dur=PDur(1,6), echo=.75, amp=.5, lpf=800).follow(p2).every(12, 'stutter', 2)






