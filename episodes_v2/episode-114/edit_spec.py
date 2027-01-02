GAP=.85
CAPY=dict()
STORY=[('X',52,92,[("You can punch this. Why can't you rest on it?",["YOU CAN PUNCH IT.","*WHY CAN'T YOU","REST ON IT?"])],None),
 ('A',14,92,[("Corn starch and water. Bob hits it: like a rock!",["CORN STARCH","AND WATER.","*LIKE A ROCK!"])],None),
 ('C',92,99,[("But he rests his fist on it... and slowly, down it goes.",["HE RESTS HIS FIST.","*DOWN IT GOES..."])],None),
 ('S',10,84,[("Pull it out, fast? Stuck!",["PULL IT OUT, FAST?","*STUCK!"])],None),
 ('D',84,91,[("Pull slowly, and it lets go.",["PULL SLOWLY:","*IT LETS GO."])],None)]
EXPL=[("So why is it hard one moment, and soft the next? It's full of tiny starch grains, with a little water between them. Push slowly, and the grains slip out of the way.",["TINY GRAINS,","A LITTLE WATER.","PUSH SLOWLY:","*THE GRAINS SLIP."]),
 ("Hit it fast, and they have no time. They jam together, and it's solid for a moment.",["HIT IT FAST:","*THEY JAM.","SOLID","*FOR A MOMENT."]),
 ("But stand still on it, and the jam lets go. And you sink.",["STAND STILL?","THE JAM LETS GO.","*YOU SINK."]),
 ("It's a traffic jam. Everyone in a rush, and nobody gets through.",["LIKE A CROWD","AT A DOOR:","*RUSH = STUCK."]),
 ("Try it! Mix two cups of corn starch with one cup of water. Then punch it.",["*TRY IT!","2 CUPS CORN STARCH,","1 CUP WATER.","*THEN PUNCH IT."])]
PAY=('X',56,90,"Could you run across a pool of it?",["COULD YOU RUN","*ACROSS A POOL OF IT?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[41,48,53,57]]
FX=[('thud',0,(60-52)/30,dict(g=.45)),('thud',0,(82-52)/30,dict(g=.45)),('thud',1,(38-14)/30,dict(g=.45)),('thud',1,(60-14)/30,dict(g=.45)),('thud',1,(82-14)/30,dict(g=.45)),('rustle',3,(26-10)/30,dict(d=.4,g=.2)),('rustle',3,(50-10)/30,dict(d=.4,g=.22)),('pop',4,(158-84)/30,dict(f=170,g=.25)),('thud',5,(60-56)/30,dict(g=.4)),('thud',5,(82-56)/30,dict(g=.4))]
