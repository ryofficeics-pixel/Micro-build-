STORY=[('A',176,95,[("Can a shadow be yellow?",["CAN A SHADOW", "*BE YELLOW?"])],None),
 ('W',4,138,[("A white wall. Red light. Plus green light. Yellow!",["A WHITE WALL.","RED LIGHT.","PLUS GREEN...","*YELLOW!"])],None),
 ('X',116,110,[("Add blue. And the wall turns white!",["ADD BLUE.", "*THE WALL TURNS WHITE!"])],None),
 ('C',148,110,[("Look: yellow, pink, blue-green shadows!",["LOOK AT THE SHADOWS:", "*YELLOW, PINK, BLUE-GREEN."])],None),
 ('A',238,102,[("Together, the middle turns black!",["TOGETHER:", "*THE MIDDLE TURNS BLACK!"])],None)]
EXPL=[("Here's why. Red, green, and blue light together look white.",["HERE'S WHY.","RED, GREEN AND BLUE","*TOGETHER LOOK WHITE."]),
 ("The ball blocks one lamp here. But the other two still get there.",["THE BALL BLOCKS ONE LAMP.","*THE OTHER TWO GET THERE."]),
 ("No blue? Then red and green are left. That's yellow.",["NO BLUE?","RED + GREEN","*= YELLOW."]),
 ("No green? Red and blue make pink. No red? Green and blue make this color.",["NO GREEN? PINK.","NO RED?","*BLUE-GREEN."]),
 ("And where all three are blocked, there is no light at all. Black.",["ALL THREE BLOCKED?","*NO LIGHT. BLACK."]),
 ("Your screen does the same. Every dot on it is just red, green, and blue.",["YOUR SCREEN DOES THIS.","EVERY DOT:","*RED, GREEN, BLUE."])]
PAY=('C',206,120,"Which color is your shadow?",["WHICH COLOR","*IS YOUR SHADOW?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('pop',1,16/30,dict(f=300,g=.35)),('pop',1,70/30,dict(f=300,g=.35)),('pop',2,24/30,dict(f=300,g=.35)),('chime',2,30/30,dict(f=523,g=.2)),('rustle',4,.7,dict(d=1.8,g=.15))]
