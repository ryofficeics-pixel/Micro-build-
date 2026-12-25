import json,os; T_=json.load(open(os.path.join(os.path.dirname(__file__),'times.json')))
STORY=[('A',70,110,[("Why does a doorknob bite you?",["WHY DOES A","*DOORKNOB BITE?"])],None),
 ('W',1,100,[("This ball is you, after walking on a carpet. Full of charge.",["THIS BALL IS YOU,","AFTER A CARPET.","*FULL OF CHARGE."])],None),
 ('X',74,74,[("Closer. Closer. Zap!",["CLOSER...","*ZAP!"])],None),
 ('C',118,100,[("It didn't even touch. It jumped through the air.",["IT NEVER TOUCHED.","*IT JUMPED THROUGH","THE AIR."])],None),
 ('A',200,100,[("Even closer? Smaller sparks, but more of them.",["EVEN CLOSER?","*SMALLER, BUT MORE."])],None)]
EXPL=[("Here's why. Your shoes rub electrons off the carpet, and they pile up on you.",["HERE'S WHY.","SHOES RUB OFF","*ELECTRONS."]),
 ("They push each other. They all want off. That push is called voltage.",["THEY PUSH EACH OTHER.","*THAT'S VOLTAGE."]),
 ("Air normally blocks them. But not at any price.",["AIR BLOCKS THEM.","*USUALLY."]),
 ("Three thousand volts for every millimeter. That's enough to tear air apart.",["3,000 VOLTS","PER MILLIMETER","*TEARS AIR APART."]),
 ("Then the air itself conducts. It gets hotter than the surface of the Sun, and glows.",["NOW AIR CONDUCTS.","*HOTTER THAN THE","SUN'S SURFACE."]),
 ("Lightning is the same thing, just much, much bigger. And for the doorknob? Touch it with a key first.",["LIGHTNING:","SAME, BUT HUGE.","*DOORKNOB TIP:","TOUCH IT WITH","A KEY FIRST."])]
PAY=('X',196,100,"Why does it zap more in winter?",["WHY MORE ZAPS","*IN WINTER?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[43,50,55,62]]
FX=[('pop',i,(t-s)/30,dict(f=190,g=.5 if i==2 else .35)) for i,(s,n) in enumerate(((70,60),(1,95),(74,74),(118,90),(200,96))) for t in T_ if 0<=t-s<n]
