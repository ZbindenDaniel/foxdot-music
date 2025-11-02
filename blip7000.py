Clock.bpm=100

a0 >> sawbass(amp=.1,dur=[[1,1,1,1],1,1,1,1/3,2/3,1], echo=[1/3,1/3,2/3], bend=[-.1,0,0,0,0])

a1 >> play("X",amp=.3,sample=3,dur=4/3, delay=1/3, room=4, mix=.2, echo=[1/3,0,1/3,[0,1]])

a2 >> sitar(amp=.3,dur=[1/3,5/3,[2/3,1/3,2/3,2/3],1,1,1])

print(sum([6-2/3,1/3,1/3,1/3,1/3,4/3]))

#a3 >> space(var([3,0,2,4,5,0],[6-1/3,1/3,1/3,1/3,1/3,1]),amp=.3, dur=var([1/3,1/6],[3,1,8,8,3,1,10,6]),delay=1/3, lpf=1200, hpf=2000, pan=linvar([1,-1],16))

q1 >> blip(amp=.2, dur=var([(2/3,1),1/3,(2/3,1),1/3],[2,3,3,4, 4,4,3,1]),sus=2/3,oct=[[4,4,6],[4,[4,5,6],4,5,4,4],[4,5,5,4,6,6,5,5]], delay=14/3, rate=.4).follow(a2)#.stop()

#p1 >> play("-", dur=1)#.stop()

#a4 >> play("(--.[--])(.-.-.)[--]", dur=[1/3,2/3], amp=.3).stop()

a6 >> play("t", dur=1, amp=.5, delay=2+2/3, pan=[-1,1], lpf=800, sample=5, echo=var([0,1/3],[4,2,2,2]),echotime=4)

print(Player.get_attributes())

a6.stop()
a3.stop()

print(SynthDefs)
