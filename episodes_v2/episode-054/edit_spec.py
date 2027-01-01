GAP=.85
CAPY=dict()
STORY=[('S',8,160,[("Yikes! How can Luna make this paper fall slowly?",["YIKES!","*HOW CAN SHE MAKE","THIS PAPER FALL SLOWLY?"])],None),
 ('U',14,120,[("It's just a strip of paper, with a paper clip.",["JUST A STRIP OF PAPER,","*AND A PAPER CLIP."])],None),
 ('O',28,135,[("Now she folds out two wings. And it spins, all by itself!",["NOW WITH TWO WINGS.","*IT SPINS!","ALL BY ITSELF."])],None),
 ('C',62,90,[("Bob can't stop staring.",["*BOB CAN'T STOP","STARING."])],None),
 ('T',92,110,[("Three times slower. What a soft landing!",["*3 TIMES SLOWER.","A SOFT LANDING!"])],None)]
EXPL=[("So why does it spin? As it falls, air pushes up on both wings. And they lean opposite ways.",["WHY DOES IT SPIN?","*THE WINGS LEAN","OPPOSITE WAYS."]),
 ("So the air pushes one wing forward, and the other one back. Round it goes!",["ONE WING FORWARD,","ONE WING BACK.","*ROUND IT GOES!"]),
 ("Spinning wings cut through fast air. And fast air pushes up much harder. So it falls slowly.",["FAST WINGS MEET","FAST AIR.","*THE PUSH UP GROWS."]),
 ("This one turns about twelve times a second. Maple seeds do the same trick.",["*12 TURNS","A SECOND.","MAPLE SEEDS DO IT TOO."]),
 ("Try it. Cut a strip, fold two wings, add a paper clip, and drop it.",["TRY IT:","CUT, FOLD TWO WINGS,","ADD A CLIP.","*DROP IT."])]
PAY=('C',120,90,"Which way will yours spin?",["WHICH WAY","*WILL YOURS SPIN?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[41,48,53,60]]
FX=[('pop',0,(58-8)/30,dict(f=200,g=.8)),('whoosh',0,.6,dict(d=1.1,g=.45,f=650)),('rustle',1,(52-14)/30,dict(d=.4,g=.4)),('whoosh',1,(56-14)/30,dict(d=.9,g=.4,f=600)),('whoosh',2,.3,dict(d=3.2,g=.45,f=620)),('whoosh',3,.1,dict(d=2.2,g=.4,f=620)),('whoosh',4,.05,dict(d=.9,g=.35,f=620)),('pop',4,(122-92)/30,dict(f=240,g=.35))]
