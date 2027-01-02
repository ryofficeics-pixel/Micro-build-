cd /home/user/Micro-build-; S=/tmp/claude-0/s/869988156575/scratchpad; export PYTHONPATH=$S/lib MB_V2_WORK=$S
p(){ mkdir -p $S/v4/ep$1/fn; rm -f "$S/v4/ep$1/fn/B_*.png"; if ls $S/v4/ep$1/fr/B_0001.png >/dev/null 2>&1; then ln -sf $S/v4/ep$1/fr/B_*.png $S/v4/ep$1/fn/; PATCH=$S/v4/ep$1/fr pipeline/v4/render.sh episodes_v2/episode-$1 $S/v4/ep$1/fn "$2"; else pipeline/v4/render.sh episodes_v2/episode-$1 $S/v4/ep$1/fn "$2"; fi; echo done $1; }
case $1 in
1) p 001 'A|1|72|10;X|1|72|10;W|10|99|10;C|1|108|10;Y|1|108|10';;
2) p 002 'A|1|72|10;X|1|72|10;W|5|106|10;C|1|108|10;Y|1|108|10';;
3) p 003 'A|1|72|10;X|1|72|10;W|100|189|10;C|73|180|10;Y|181|288|10';;
4) p 004 'A|1|72|10;X|1|72|10;W|80|169|10;C|1|108|10;Y|91|198|10';;
5) p 005 'A|91|162|10;X|1|72|10;W|1|90|10;C|55|162|10;Y|1|108|10';;
6) p 006 'A|91|162|10;X|1|84|10;W|1|90|10;B|1|60|16;C|55|162|10;Y|1|108|10';;
7) p 007 'A|1|72|10;X|1|72|10;Z|1|54|10;W|20|115|10;B|1|60|16;C|55|126|10;Y|1|84|10';;
esac
