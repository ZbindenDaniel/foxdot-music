
Clock.bpm = 140

d1 >> play(".---.-.-", sample=6, echo=.5, room=1)

d2 >> play(".xxx.x.x", sample=(4,5),delay=(0,1,2), echo=2, room=1)

ch = P[0,2] + var([0,3],[1,1])
p1 >> blip(ch)
