p1 >> pluck(4,echo=(1,.5),echotime=4,dur=[4,2,2],oct=3, lpf=800, sus=[2,1,1], amplify=linvar([1,1.3],8), pan=linvar([1,-1],12))
m=[2,6,4,4,2,6,4,5,3,4]
s2 >> bass(dur=m, sus=m, echo=0, lpf=1200, room=1, buf=1, drive=var([.1,0,.05],[m,4]))

p3 >> play("c", dur=[1,(5,3),[4,4,8,8,16,16]], sample=4, echo=var([0,1,.5],8))

p4 >> play("-..-",amplify=var([1,0],[32,64,32]),rate=2, echo=.25)

p5 >> play("y", dur=[2,2,2,2,2,1,2,1,1,2,4,.5,1.5], sample=1)

p6 >> play("y", dur=[2,2,2,2,2,2,4],delay=1, sample=2)

p7 >> space([2,4,3,3] , chop=[4,[4,2],2,[4,4,2]], amplify=linvar([0,1],[16,64,128]),lpf=linvar([600,1600],[32]))

p8 >> space([2,[3,6],3,3] , chop=[4,[4,2],2,[4,2,2]], delay=2, amplify=var([1,0],[6,6,6,12]),lpf=p7.lpf)

p9 >> play("V",dur=[1,[2,2,1],2,[2,1]], pan=[1,[.5,-1],1,-1,[1,.5],-1],amp=.8)

Clock.bpm=140

p8.stop()
p7.stop()

a0 >> play("--[--]")

p1.stop()

a1 >> play("w", dur=var([2.5,1.5,.5,1],[[1,1,[2,2,4],[3,5]]]), sample=1, rate=[[.6,.6,.4],.4],amp=.6,delay=1.5)# *****

a2 >> play("x", dur=5)


p6.stop()
s2.stop()

a3 >> play("c", dur=1, spin=P[:200],rate=.6, echotime=[2,4,6], echo=[0,0,[0,.5],[0.5,0]],pan=[-1,1,-1])



print(Player.get_attributes())
