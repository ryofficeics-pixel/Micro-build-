# 17.0 s animation + 22 s explainer. Narration starts are checked by edit.py
SHOTS=[('A',1,130),('B',1,54),('W',20,104),('X',66,65),('C',20,85,'L','Bob'),('D',1,666),('Z',33,72,'L','Bob')]
CHORDS=[[41,48,53,60],[45,52,57,64],[43,50,55,62],[48,55,60,64]]
VO=[(.2,"Could a tissue save you from a fall?",["COULD A TISSUE","*SAVE YOU FROM A FALL?"]),
 (2.5,"It's only paper. But look. He floats down at walking pace.",["IT'S ONLY PAPER.","BUT LOOK.","HE FLOATS DOWN","*AT WALKING PACE."]),
 (6.9,"Just four threads, and a lot of air.",["JUST FOUR THREADS,","*AND A LOT OF AIR."]),
 (9.9,"Feel that? The air is pushing back.",["FEEL THAT?","*THE AIR IS PUSHING BACK."]),
 (13.1,"And lands on his feet.",["AND LANDS","*ON HIS FEET."]),
 (14.75,"Here's why. As it drops, the tissue has to shove air aside. And the air pushes back. That's drag.",["HERE'S WHY.","AS IT DROPS,","THE TISSUE HAS TO","SHOVE AIR ASIDE.","AND THE AIR PUSHES BACK.","*THAT'S DRAG."]),
 (21.85,"Fall faster, and it pushes harder, until the push matches his weight. Then he stops speeding up.",["FALL FASTER,","AND IT PUSHES HARDER,","UNTIL THE PUSH","MATCHES HIS WEIGHT.","THEN HE STOPS","*SPEEDING UP."]),
 (28.05,"That's his terminal speed. With no tissue, it's four times faster.",["THAT'S HIS","*TERMINAL SPEED.","WITH NO TISSUE,","*IT'S 4 TIMES FASTER."]),
 (32.25,"But you're thousands of times heavier. You'd need a tissue bigger than a tennis court.",["BUT YOU'RE THOUSANDS","OF TIMES HEAVIER.","YOU'D NEED A TISSUE","*BIGGER THAN A TENNIS COURT."]),
 (37.1,"What would you use as a parachute?",["WHAT WOULD YOU USE","*AS A PARACHUTE?"])]
FX=[('rustle',.1,dict(d=1.6,g=.7)),('rustle',6.2,dict(d=1.8,g=.7)),('rustle',9.7,dict(d=1.8,g=.8)),('thud',12.45,dict(g=.5)),('pop',21.0,dict(f=300)),('whoosh',21.7,dict(d=.6,g=.8)),('pop',25.2,{}),('whoosh',27.9,dict(d=.6,g=.8)),('pop',28.55,{}),('pop',30.45,dict(f=200)),('whoosh',32.1,dict(d=.6,g=.8)),('pop',35.3,{}),('rustle',37.2,dict(d=1.5,g=.9))]
