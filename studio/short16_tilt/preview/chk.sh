cd /tmp/pv
cat head16.luau full.luau | sed "s/__A/0/;s/__B/4994/" > full_run.luau
python3 run.py full_run.luau 16 | grep -v KB | tail -3 | cut -c1-600; python3 ana.py > ana.txt; sed -n "/PEOPLE/,/HEAD/p" ana.txt
