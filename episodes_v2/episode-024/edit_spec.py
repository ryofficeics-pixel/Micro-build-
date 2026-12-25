STORY=[('A',1,120,[("Can you pull the cloth, and leave Bob standing?",["CAN YOU PULL THE CLOTH,","*AND LEAVE BOB STANDING?"])],None),
 ('B',1,96,[("He has his doubts.",["*HE HAS HIS DOUBTS."])],None),
 ('W',1,130,[("One pull. Slowed down forty times.",["ONE PULL.","*SLOWED DOWN","40 TIMES."])],None),
 ('X',14,110,[("The cloth is gone, before he can follow.",["THE CLOTH IS GONE,","*BEFORE HE CAN FOLLOW."])],None),
 ('Y',1,108,[("He slid half a centimetre.",["HE SLID","*HALF A CENTIMETRE."])],None)]
EXPL=[("Here's why. Things at rest stay at rest, until something pushes them. That's inertia.",["HERE'S WHY.","THINGS AT REST","STAY AT REST,","UNTIL SOMETHING","PUSHES THEM.","*THAT'S INERTIA."]),
 ("Here, the only push is rubbing from the cloth. And it's weak.",["HERE, THE ONLY PUSH","IS RUBBING","FROM THE CLOTH.","*AND IT'S WEAK."]),
 ("Pull fast, and it rubs for just a twentieth of a second.",["PULL FAST,","AND IT RUBS FOR JUST","*A 20TH OF A SECOND."]),
 ("Pull slowly, and it has all the time it needs. He comes along.",["PULL SLOWLY,","AND IT HAS","ALL THE TIME IT NEEDS.","*HE COMES ALONG."]),
 ("When a bus starts suddenly, your feet leave first. You stay behind.",["WHEN A BUS","STARTS SUDDENLY,","YOUR FEET LEAVE FIRST.","*YOU STAY BEHIND."]),
 ("Try it. A sheet of paper, under a plastic cup. Pull fast, and level.",["*TRY IT.","A SHEET OF PAPER,","UNDER A PLASTIC CUP.","*PULL FAST, AND LEVEL."])]
PAY=('Y',1,108,"Would you risk your best plates?",["*WOULD YOU RISK","YOUR BEST PLATES?"])
CHORDS=[[45,52,57,61],[40,47,56,59],[43,50,58,62],[45,54,57,64]]
FX=[('whoosh','W0',.6,dict(g=.5,d=1.2)),('rustle','W0',.7,dict(d=1.2,g=.4)),('rustle','X0',.3,dict(d=1.0,g=.35)),('pop',2,2.3,{})]
