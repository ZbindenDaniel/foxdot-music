print(SynthDefs)

m = [1,3,5,5,5,3,5]
b = [1/4,1/4,1/4,1/4,1/2,2.5]
print(len(m), len(b), sum(b))
p1 >> sawbass(m,dur=b, amp=.3,amplify=linvar([1,0],120), room=2, mix=.1, lpf=800)

p4 >> play(".V", amp=.3,amplify=linvar([1,0],120))#.stop()

p3 >> gong([1,2,1,1,2,1,1,3,1,1,2,3], amp=.2,amplify=linvar([1,0],132),pan=linvar([-1,1],48), dur=var([.5,.25],[7,1,6,2]))

p5 >> play("...(1234?)",amp=.2,dur=16,pan=linvar([-1,1],60))

p6 >> pads([1,var([2,1,3],[4,2,2]),1],amp=.2,pan=linvar([-1,1],12), dur=.25,sus=1, echo=[0,1],lpf=900)

p7 >> play("(.mc)(.m)[cc].",amp=.3, amplify=linvar([1,0],32), dur=1,delay=2, echo=1/16,echotime=8, lpf=800)



