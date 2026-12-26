import runpy as _r
_T=_r.run_path('episodes_v2/episode-048/stage.py')['ticks']
STORY=[('A',1,112,[("How do they agree without talking?",["HOW DO THEY AGREE","*WITHOUT TALKING?"])],None),
 ('W',60,176,[("Three metronomes. Each one ticks alone.",["THREE METRONOMES.","*EACH TICKS ALONE."])],None),
 ('X',100,190,[("But their board can roll, just a little.",["THEIR BOARD","*CAN ROLL A LITTLE."])],None),
 ('C',178,322,[("Now listen. One tick.",["NOW LISTEN.","*ONE TICK."])],None),
 ('W',252,328,[("All in step.",["*ALL IN STEP."])],None)]
EXPL=[("Here's why. When a pendulum swings right, it pushes the board left.",["HERE'S WHY.","IT SWINGS RIGHT,","*THE BOARD GOES","LEFT."]),
 ("That tiny move nudges all the others.",["THAT TINY MOVE","*NUDGES ALL","THE OTHERS."]),
 ("One that is early gets held back. One that is late gets a push.",["EARLY?","HELD BACK.","*LATE?","PUSHED ON."]),
 ("Nudge by nudge, they drift together. Then every push adds up.",["NUDGE BY NUDGE,","*THEY DRIFT","TOGETHER."]),
 ("On a solid table, the nudge is lost. They never agree.",["ON A SOLID TABLE,","NO NUDGE.","*THEY NEVER AGREE."]),
 ("Fireflies do it with light. And you do it when you clap in a crowd.",["FIREFLIES DO IT","WITH LIGHT.","*YOU DO IT","WHEN YOU CLAP."])]
PAY=('C',214,322,"Have you ever walked in step by accident?",["EVER WALKED IN STEP","*BY ACCIDENT?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('pop',i,(f-s[1])/30,dict(f=(250,275,300)[j],g=.34,pan=(-.4,0.,.4)[j])) for i,s in enumerate(STORY+[PAY]) for f,j in _T(s[1],s[2]-3)]
