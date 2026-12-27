cd /home/claude/p3; N=$(python3 -c "import json;print(int(json.load(open('tempo.json'))['tot']*30))"); M=$((N/2)); python3 r.py 0 $M a.mp4 & python3 r.py $M $N b.mp4 & wait; echo FIM $N
