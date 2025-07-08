Clock.bpm = 60

p1 >> play("Y.", rate=-.8, dur=.5,echo=.5, sus=1)

p1 >> play("::", rate=[.5,-.5], dur=.5,echo=.5, sus=1, room=.1, mix=.5)

p2 >> bass([0,1], dur=2, sus=2)
