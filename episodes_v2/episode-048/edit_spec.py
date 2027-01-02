import runpy as _r,os as _o
GAP=.85
CAPY=dict()
_T=_r.run_path(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'stage.py'))['ticks']
STORY=[('X',8,152,[("Bob is the conductor. Why does nobody follow him?",["BOB CONDUCTS.","*WHY DOES NOBODY","FOLLOW HIM?"])],None),
 ('L',8,143,[("Luna puts the board on two cans. Now it can roll, just a little.",["THE BOARD ON TWO CANS:","*NOW IT CAN","ROLL A LITTLE."])],None),
 ('C',120,130,[("Watch the swings. Closer. And closer.",["WATCH THE SWINGS.","*CLOSER.","AND CLOSER."])],None),
 ('B',205,124,[("One tick! The best band ever!",["ONE TICK!","*THE BEST BAND EVER!"])],None)]
EXPL=[("So what happened? When a pendulum swings right, it pushes the board left.",["IT SWINGS RIGHT:","*THE BOARD GOES LEFT."]),
 ("The board moves just five millimeters. But that nudges all the others.",["JUST 5 MILLIMETERS.","*IT NUDGES","ALL THE OTHERS."]),
 ("One that is early gets held back. One that is late gets a push.",["EARLY? HELD BACK.","*LATE? PUSHED ON."]),
 ("Nudge by nudge, they drift together. On a solid table, they never would.",["NUDGE BY NUDGE","*THEY AGREE.","SOLID TABLE: NEVER."]),
 ("Try it with friends. Clap in a crowd, and soon you all clap together.",["TRY IT:","CLAP IN A CROWD.","*SOON YOU CLAP","TOGETHER."])]
PAY=('W',228,102,"Nobody told them to!",["NOBODY TOLD","*THEM TO!"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('pop',i,(f-s[1])/30,dict(f=(250,275,300)[j],g=.30,pan=(-.4,0.,.4)[j])) for i,s in enumerate(STORY+[PAY]) for f,j in _T('U' if s[0]=='X' else 'T',s[1],s[1]+s[2]-4)]
