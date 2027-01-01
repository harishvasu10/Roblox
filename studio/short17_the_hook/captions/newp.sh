# newp.sh OUT.jpg pack_N=tag ... sha=tag : saved packs (found by tag) -> clips -> contact sheet of the new clips
B=$(ls -d /tmp/claude-tool-results/*/ | head -1); D=/tmp/s/dl; O=$1; shift
for a in "$@"; do n=${a%%=*}; t=${a##*=}; if [ $n = sha ]; then cp $B/*$t* $D/clips_sha.json; else cp $B/*$t* $D/$n.txt; fi; done
cd /mnt/project-files/short20/captions; python3 take17.py $D | tail -3 | tee /tmp/f17/new.txt
bash look17.sh $D $O $(grep new /tmp/f17/new.txt | grep -oE "clip_[0-9]+" | sed 's/clip_0*//' | tr '\n' ' ')
