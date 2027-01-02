from ed import Ed
e=Ed()
e(2,'cam("push_steady", u, V3(SP.X - .8, 4.8, SP.Z - .8), 11.5','cam("push_steady", u, V3(SP.X - 1.2, 4.7, SP.Z - .4), 12.6')
e(2,'lerp(SP.X - 3.1, SP.X - 1.95, k)','lerp(SP.X - 3.3, SP.X - 2.3, k)')
e(2,'tip + V3(-.8, -.6, .35), f = V3(.8, .6, -.35)','tip + V3(-.8, -.3, .5), f = V3(.8, .3, -.5)')
e.save()
