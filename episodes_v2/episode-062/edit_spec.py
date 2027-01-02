GAP=.85
CAPY=dict()
STORY=[('X',90,120,[("Nobody touches this can. So what crushes it?",["NOBODY TOUCHES","THIS CAN.","*WHAT CRUSHES IT?"])],None),
 ('P',14,136,[("Bob squeezed with all he had. Not even a dent.",["BOB SQUEEZED","WITH ALL HE HAD.","*NOT EVEN A DENT."])],None),
 ('L',8,140,[("Luna fills it with hot steam, and lowers it into cold water.",["LUNA'S IDEA:","HOT STEAM INSIDE,","*INTO COLD WATER."])],None),
 ('B',108,142,[("Crunch! Was that... Bob?",["*CRUNCH!","WAS THAT... BOB?"])],None)]
EXPL=[("So what happened? The air did it. It presses on everything, as hard as a grand piano on a dinner plate.",["THE AIR DID IT.","IT PRESSES","ON EVERYTHING.","*A PIANO ON A PLATE."]),
 ("Hot steam inside pushes back just as hard. So the can stays round.",["STEAM INSIDE","*PUSHES BACK."]),
 ("Cold water turns the steam into a few drops. Now the can is nearly empty.",["COLD WATER:","STEAM BECOMES DROPS.","*NEARLY EMPTY."]),
 ("Nothing pushes back anymore. So the air outside wins.",["NOTHING","PUSHES BACK.","*THE AIR WINS."]),
 ("Try it. Rinse a plastic bottle with hot tap water. Close it tight. Put it in the fridge.",["TRY IT:","PLASTIC BOTTLE,","HOT TAP WATER.","CLOSE IT TIGHT.","*INTO THE FRIDGE."])]
PAY=('X',112,110,"Why doesn't the air crush you?",["WHY DOESN'T","*THE AIR CRUSH YOU?"])
CHORDS=[[45,52,57,60],[43,50,55,58],[41,48,53,57],[45,52,57,60]]
FX=[('thud',0,(121-90)/30,dict(g=.9)),('splash',0,(122-90)/30,dict(g=.3)),('splash',2,(80-8)/30,dict(g=.35)),('thud',3,(121-108)/30,dict(g=.9)),('whoosh',2,.3,dict(d=2.2,g=.12,f=300))]
