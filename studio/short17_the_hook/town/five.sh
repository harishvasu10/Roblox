one(){ p=$1; PAL=$p python3 ship.py /tmp/wm/ship$p.npz >/dev/null; VK=v$p python3 view.py /tmp/wm/ship$p.npz "{\"/tmp/wm/p$p.jpg\":[2.2,10.2,1.5,-0.4,5.6,30,66,1200,1290],\"/tmp/wm/q$p.jpg\":[34,3.5,-22,3,1.6,24,40,1200,700]}" 2>&1 | grep ERR; }
one 1 & one 2 & one 3 & wait; one 4 & one 5 & wait
