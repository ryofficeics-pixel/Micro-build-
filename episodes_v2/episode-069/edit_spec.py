GAP=.85
CAPY=dict()
STORY=[('X',14,110,[("Can Bob fan this thermometer colder?",["CAN BOB FAN","THIS THERMOMETER","*COLDER?"])],None),
 ('F',50,100,[("He tries hard. Not one degree.",["HE TRIES HARD.","*NOT ONE DEGREE."])],None),
 ('P',16,119,[("So Luna pours a little water on the cloth.",["SO LUNA ADDS","*A LITTLE WATER."])],None),
 ('G',4,140,[("Same fan. Same wind. And down it goes!",["SAME FAN, SAME WIND.","*DOWN IT GOES!"])],None),
 ('B',144,91,[("Seven degrees, in two minutes!",["*7 DEGREES","IN TWO MINUTES!"])],None)]
EXPL=[("So why does water matter? Water molecules hold on to each other. Only the fastest ones break free.",["WATER MOLECULES","HOLD ON.","*ONLY THE FASTEST","BREAK FREE."]),
 ("They take their energy with them. What stays behind is slower. And slower means colder.",["THEY TAKE THEIR","ENERGY ALONG.","*WHAT STAYS","IS COLDER."]),
 ("In still air, some come back. Wind sweeps them away.",["STILL AIR:","SOME COME BACK.","*WIND SWEEPS","THEM AWAY."]),
 ("So wind alone does nothing. Wet plus wind is cold. That's why you shiver after a swim.",["WET + WIND = COLD.","*THAT'S WHY YOU","SHIVER AFTER","A SWIM."]),
 ("Try it. Wet one finger, leave one dry, and hold them both up in the wind.",["*TRY IT.","ONE WET FINGER,","ONE DRY.","*FEEL THE WIND."])]
PAY=('X',20,110,"Would it work in a steamy bathroom?",["WOULD IT WORK","IN A STEAMY","*BATHROOM?"])
CHORDS=[[45,52,57,60],[48,55,60,64],[43,50,55,59],[41,48,53,57]]
FX=[('whoosh',0,.2+i*.5,dict(d=.42,g=.20,f=340)) for i in range(7)]+[('whoosh',1,.1+i*.5,dict(d=.42,g=.18,f=340)) for i in range(4)]+[('splash',2,(40-16)/30,dict(g=.28))]+[('whoosh',3,.3+i*.5,dict(d=.42,g=.18,f=340)) for i in range(8)]+[('chime',4,.5,dict(f=523))]
