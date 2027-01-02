# tfspec.py NNN : "X:20,60 T:30" from the story and closing shot; and the two cut-out arguments
import sys,runpy,re
n=sys.argv[1]; d=f'/home/user/Micro-build-/episodes_v2/episode-{n}/'; E=runpy.run_path(d+'edit_spec.py'); q={}
for s in E['STORY']: a,m=s[1],s[2]; q.setdefault(s[0],[]).extend([a+8,a+int(m*.55),a+m-12])
p=E['PAY']; q.setdefault(p[0],[]).append(p[1]+p[2]//2)
T=[l.split() for l in open('/tmp/claude-0/s/869988156575/scratchpad/v4/clothq.txt') if l.startswith(n+' ')][0][1:]
b=[t[0] for t in T if t.endswith('Bob')]; l=[t[0] for t in T if t.endswith('Luna')]
print(' '.join(f"{k}:{','.join(map(str,sorted(set(v))))}" for k,v in q.items())+'|'+f'A {b[0]} Bob 60'+'|'+(f'C {l[-1]} Luna 120' if l else ''))
