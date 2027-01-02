#!/bin/bash
# all clothes of an episode's takes, 4 at a time: cl147.sh NNN "R/Bob R/Luna ..."
cd /home/user/Micro-build-; export S=/tmp/claude-0/s/869988156575/scratchpad/v4; export MB_V2_WORK=$S/.. PYTHONPATH=$S/../lib OMP_NUM_THREADS=1
echo $2 | tr ' ' '\n' | xargs -P${CP:-2} -I{} sh -c 't={}; .venv/bin/python pipeline/v4/clothsig.py '$S'/ep'$1' ${t%%/*} ${t##*/} > '$S'/ep'$1'/cl_${t%%/*}_${t##*/}.sig; nice -n 12 .venv/bin/python pipeline/v4/cloth.py ep'$1' ${t%%/*} ${t##*/} > '$S'/ep'$1'/c${t%%/*}${t##*/}.log 2>&1; grep -hE "SIM|Error|MEND" '$S'/ep'$1'/c${t%%/*}${t##*/}.log | cut -c1-130; PYTHONPATH=$S/../lib:pipeline/v3 .venv/bin/python pipeline/v4/vestfix.py '$S'/ep'$1'/cl_${t%%/*}_${t##*/}.npz | grep VEST; echo done {}'
