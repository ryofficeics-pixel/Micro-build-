GAP=.85
CAPY=dict()
STORY=[('X',16,120,[("Luna's ball stops halfway down! What is holding it up?",["IT STOPS","HALFWAY DOWN!","*WHAT HOLDS IT UP?"])],None),
 ('O',16,150,[("The glass is full of layers. Honey, soap, water, and now oil.",["HONEY. SOAP. WATER.","*AND NOW OIL."])],None),
 ('S',104,120,[("Bob tries a steel ball. Straight to the bottom!",["BOB'S STEEL BALL?","*STRAIGHT TO","THE BOTTOM!"])],None),
 ('B',36,114,[("He knocks on the glass. The red ball only bobs.",["KNOCK, KNOCK.","*IT ONLY BOBS."])],None)]
EXPL=[("So why do they stack? Fill the same cup with each one, and weigh it. Honey is the heaviest. Oil is the lightest.",["SAME CUP,","DIFFERENT WEIGHT.","*HONEY WINS."]),
 ("That's density. The heavy liquid slides under the light one. So the layers sort themselves.",["THAT'S DENSITY.","HEAVY SLIDES UNDER.","*LAYERS SORT","THEMSELVES."]),
 ("The red ball is three percent heavier than water, but lighter than soap. So it sinks in water, and floats on soap.",["3% HEAVIER THAN WATER.","LIGHTER THAN SOAP.","*IT FLOATS ON SOAP!"]),
 ("Steel is heavier than all of them. So nothing can hold it up.",["STEEL IS HEAVIER","THAN ALL OF THEM.","*NOTHING HOLDS IT."]),
 ("Try it. Honey first, then dish soap, water, and oil. Pour slowly, over a spoon.",["TRY IT:","HONEY, SOAP,","WATER, OIL.","*POUR SLOWLY."])]
PAY=('D',150,90,"Where would a grape stop?",["WHERE WOULD","*A GRAPE STOP?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[41,48,53,57],[43,50,55,62]]
FX=[('splash',0,(42-16)/30,dict(g=.4)),('splash',1,(36-16)/30,dict(g=.25)),('splash',2,(126-104)/30,dict(g=.5)),('pop',2,(140-104)/30,dict(f=230,g=.35)),('pop',3,(46-36)/30,dict(f=260,g=.4)),('pop',3,(58-36)/30,dict(f=260,g=.4)),('pop',3,(92-36)/30,dict(f=260,g=.35)),('pop',3,(104-36)/30,dict(f=260,g=.35))]
