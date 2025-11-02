Quarks.uninstall("FoxDot")

Quarks.install("FoxDot")



//foxdot-env\Scripts\activate

//CTRL + B
FoxDot.start;


FoxDot.stop



(
SynthDef(\deepbass, {
    |freq=110, amp=0.6, sus=0.2, gate=1|
    var env = EnvGen.kr(Env.adsr(0.01, 0.1, 0.5, 0.2), gate, doneAction:2);
    var sig = Saw.ar(freq) * env * amp;
    sig = LPF.ar(sig, 600);
    Out.ar(0, sig!2);
}).add;
)










// not working
(
SynthDef(\vinyl, {
    |out=0, amp=0.1|
    var sig = Dust2.ar(200) * amp;  // sparse crackles
    sig = LPF.ar(sig, 5000);        // soften highs
    Out.ar(out, sig ! 2);
}).add;
)