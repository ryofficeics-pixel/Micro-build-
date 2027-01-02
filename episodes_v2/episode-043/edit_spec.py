GAP=.85
CAPY=dict()
STORY=[('X',8,110,[("Help! Who is that giant behind Bob?",["HELP!","*WHO IS THAT GIANT?"])],None),
 ('B',14,90,[("It copies every move he makes.",["IT COPIES","*EVERY MOVE."])],None),
 ('T',4,126,[("Luna steps back with the light. And the giant shrinks!",["LUNA STEPS BACK.","*THE GIANT SHRINKS!"])],None),
 ('C',116,98,[("She comes closer. It grows again!",["SHE COMES CLOSER.","*IT GROWS AGAIN!"])],None),
 ('G',20,120,[("Wait. That's his own shadow! Now Bob loves it.",["IT'S HIS OWN SHADOW!","*NOW BOB LOVES IT."])],None)]
EXPL=[("So what happened? Light goes in straight lines. Bob blocks some of them, and that leaves a shadow.",["WHAT HAPPENED?","LIGHT GOES STRAIGHT.","*BOB BLOCKS SOME."]),
 ("The lines spread out as they go. The farther they get, the wider they are.",["THE LINES SPREAD:","*FARTHER IS WIDER."]),
 ("So when the light is close to Bob, he blocks a much wider fan. Giant shadow!",["LIGHT CLOSE TO BOB:","HE BLOCKS MORE.","*GIANT SHADOW!"]),
 ("If the wall is twice as far from the light as you are, your shadow is twice your size.",["WALL TWICE AS FAR:","*SHADOW TWICE","YOUR SIZE."]),
 ("Try it tonight. One phone light, a dark room, and your hands.",["TRY IT TONIGHT:","A PHONE LIGHT,","A DARK ROOM,","*YOUR HANDS."])]
PAY=('G',35,116,"Want to be a giant? Stand close to the light!",["WANT TO BE A GIANT?","*STAND CLOSE","TO THE LIGHT!"])
CHORDS=[[41,48,53,56],[43,50,55,58],[45,52,57,60],[48,55,60,63]]
FX=[('whoosh',3,.6,dict(g=.13)),('chime',4,1.3,dict(f=520,g=.18))]
