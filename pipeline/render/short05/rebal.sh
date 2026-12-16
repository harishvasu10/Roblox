cd /tmp/rv
while [ $(ls c101 | wc -l) -lt 39 ]; do sleep 5; done
sleep 3; pkill -f "run.sh 1 101 2 3 4" ; sleep 1; pkill -f "clip05.mjs 2 " 
rm -rf c02
(setsid nohup bash run.sh 2 3 4 5 6 > a.log 2>&1 &)
while pgrep -f "run.sh 27 28" > /dev/null; do sleep 20; done
bash run.sh 13 14 36 37 > d.log 2>&1
