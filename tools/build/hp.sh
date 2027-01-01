cd /home/claude/g; WHO=hp python3 char_n.py 2>&1 | grep -i "error\|^head"; WHO=hp python3 tex_n.py 2>&1 | grep -i error; python3 hpview.py $1 2>&1 | grep -i "error"
