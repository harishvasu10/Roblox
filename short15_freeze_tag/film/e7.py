from ed import Ed
e=Ed()
e(2,'V3(SP.X - 2.3, 3.2, SP.Z - 1.35), f = V3(-.8, -.1, -.6)','V3(SP.X - 2.0, 3.0, SP.Z - 1.75), f = V3(-.6, -.1, -.8)')
e(2,'SP.Z + lerp(-.8, 1.35, k)','SP.Z + lerp(.6, 1.75, k)')
e(2,'V3(SP.X - 1.95, 3.3, SP.Z - .9):Lerp(V3(SP.X - 1.75, 3.35, SP.Z + .05), k)','V3(SP.X - 2.0, 3.6, SP.Z + .3):Lerp(V3(SP.X - 1.55, 3.6, SP.Z + .75), k)')
e(2,'V3(SP.X - 2.0, 4.2, SP.Z + 1.2):Lerp(V3(SP.X + .1, 3.7, SP.Z + 1.35), k)','V3(SP.X - 1.7, 3.7, SP.Z + 1.9):Lerp(V3(SP.X + .05, 3.7, SP.Z + 1.45), k)')
e(2,'A("Hero", SP.X - 3.9, 0, SP.Z - .4, lerp(-30','A("Hero", SP.X - 4.2, 0, SP.Z - .4, lerp(-30')
e(2,'A("Hero", SP.X - 3.1, 0, SP.Z - .8, -72','A("Hero", SP.X - 3.3, 0, SP.Z + .4, -72')
e.save()
