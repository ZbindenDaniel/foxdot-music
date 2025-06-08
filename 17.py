

p1 >> play("mP", dur =PDur(7,8))

p3 >> play("..XX", dur =PDur(7,8))
 
c = [4,5,6,3,0]
d = P[2,1,1,2,rest(2)]
p4 >> space(c,dur=d,oct=(4,3,5), sus=2.5)
