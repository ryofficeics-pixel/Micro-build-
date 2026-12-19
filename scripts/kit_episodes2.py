"""Episode table for kit-based episodes 061-120 (appends to kit_episodes.EPISODES; consumed by gen_kit_episodes.py).
Same rules as kit_episodes.py: 8 narration lines (budgets 11,8,8,6,8,10,6,5), line 9 is the fixed sign-off."""
from kit_episodes import ep, validate

_HARD, _SPRING = {}, {"spring": True}
_BLOCK, _HULL = {}, {"hull": True}
_ALIGN, _BOND = {}, {"bond": True}
_PLAIN, _BRACE, _ARCHB = {}, {"brace": True}, {"arch": True}

# ---- beams ------------------------------------------------------------------------------------------------------------
ep(61, "planks-on-edge", "Why Planks Stand On Edge", "Why stand a plank on edge?", "beam", dict(L=1.6, t=0.06), dict(L=1.6, t=0.18),
   "A plank is far stiffer on its edge than lying flat, because bending stiffness grows with the cube of its depth.",
   ["A flat plank across two supports. Heavy crate. Sag.", "Lying flat, it bends easily.", "Luna turns the plank onto its edge.", "Depth is what stiffens.",
    "Same plank, same crate, two orientations.", "Flat bends a lot; on edge it hardly moves.", "Stand it on edge.", "Edge up, strong up."])
ep(62, "floor-joists", "Why Floors Need Joists", "Why do floors need joists?", "beam", dict(L=1.9, t=0.08), dict(L=1.9, t=0.08, mid=True),
   "A joist under the middle of a floor board turns one long span into two short ones, which flex far less.",
   ["A long floor board, one heavy crate.", "No support underneath means a big sag.", "Bob slides a joist under the middle.", "Short spans flex less.",
    "Same board, same crate, with and without.", "Unsupported sags; with the joist it stays flat.", "Support the span.", "Underneath matters."])
ep(63, "shelf-brackets", "Why Shelves Need Brackets", "Why do shelves need brackets?", "beam", dict(L=1.7, t=0.06), dict(L=1.7, t=0.06, mid=True),
   "A bracket under the middle of a shelf shares the load and cuts the free span, so the shelf stays flat.",
   ["A long thin shelf, loaded with a heavy box.", "It bows in the middle.", "Max adds a bracket under the centre.", "The bracket shares the load.",
    "Same shelf, same box, one bracket.", "Without it, the shelf sags; with it, flat.", "Brackets keep shelves flat.", "Support saves shelves."])
ep(64, "bridge-piers", "Why Long Bridges Have Piers", "Why do long bridges have piers?", "beam", dict(L=1.9, t=0.1), dict(L=1.9, t=0.1, mid=True),
   "A pier in the middle of a long bridge deck splits one long span into two shorter ones, which bend much less.",
   ["A long span with a heavy truck on it.", "The longer the span, the more it bends.", "Luna adds a pier in the middle.", "Two short spans, not one long.",
    "Same deck, same truck, with and without.", "No pier sags; with a pier it barely moves.", "Piers shorten the span.", "Break up long spans."])
ep(65, "tall-roof-beams", "Why Roof Beams Are Tall", "Why are roof beams tall?", "beam", dict(L=1.8, t=0.08), dict(L=1.8, t=0.22),
   "Making a beam taller stiffens it far more than making it wider, so roof beams are deep rather than wide.",
   ["A thin roof beam carries a heavy load.", "It sags more than it should.", "Bob swaps in a taller beam.", "Height multiplies stiffness.",
    "Same span, same load, two heights.", "The thin beam droops; the tall beam stays level.", "Make beams tall.", "Tall beams, safe roofs."])
# ---- tilt ---------------------------------------------------------------------------------------------------------------
ep(66, "forklift-low", "Why Forklifts Carry Loads Low", "Why do forklifts carry loads low?", "tilt", dict(bw=0.4, hh=0.7, com=0.85), dict(bw=0.4, hh=0.7, com=0.2),
   "A load carried low keeps the combined centre of weight low, so the vehicle can lean much further before tipping.",
   ["A tall block with a heavy top, on a tilting board.", "Tilt it, and it falls.", "Bob lowers the weight to the base.", "Low weight, steady block.",
    "Same block, same tilt, different weight height.", "High weight tips early; low weight stays upright.", "Carry loads low.", "Low load, safe ride."])
ep(67, "tall-trucks-tip", "Why Tall Trucks Tip", "Why do tall trucks tip easily?", "tilt", dict(bw=0.4, hh=0.95, com=0.5), dict(bw=0.4, hh=0.35, com=0.5),
   "A taller body raises the centre of weight, so a smaller lean is enough to tip it over.",
   ["A tall, boxy block on a tilting board.", "A small tilt, and over it goes.", "Luna builds a lower block, same width.", "Lower means steadier.",
    "Both boards tilt the same amount.", "The tall block falls; the low one holds.", "Height makes tipping easy.", "Stay low."])
ep(68, "wide-stools", "Why Stools Have Wide Legs", "Why do stools splay their legs?", "tilt", dict(bw=0.22, hh=0.6, com=0.5), dict(bw=0.75, hh=0.6, com=0.5),
   "A wider base lets an object tilt further before its centre of weight passes over the edge.",
   ["A stool with a narrow base. Tilt the floor.", "It tips almost at once.", "Max gives the next stool a wide base.", "Wide bases tip later.",
    "Same height, two base widths.", "The narrow stool falls; the wide one stays.", "Wider base, steadier seat.", "Stand wide, stay up."])
ep(69, "lamp-bases", "Why Lamps Have Heavy Bases", "Why do lamps have heavy bases?", "tilt", dict(bw=0.3, hh=0.9, com=0.8), dict(bw=0.3, hh=0.9, com=0.15),
   "Putting the heavy part at the bottom lowers the centre of weight, so a tall lamp is hard to knock over.",
   ["A tall lamp with the weight up high.", "The red dot sits near the top.", "Luna puts the weight in the base.", "Heavy base, low dot.",
    "Same lamp, same tilt, different weight.", "Top-heavy tips early; base-heavy stays standing.", "Weight goes down low.", "Heavy base, steady lamp."])
ep(70, "wrestlers-crouch", "Why Wrestlers Crouch Low", "Why do wrestlers crouch low?", "tilt", dict(bw=0.3, hh=0.9, com=0.5), dict(bw=0.6, hh=0.45, com=0.5),
   "A low, wide stance has a low centre of weight over a wide base, so it takes a big push to tip it.",
   ["A tall, narrow shape on a tilting board.", "A small tilt, and it falls.", "Max builds one low and wide.", "Low and wide is steady.",
    "Same tilt, two stances.", "The tall one tips; the low, wide one holds.", "Crouch low, spread wide.", "Stay low, stay up."])
# ---- seesaw -------------------------------------------------------------------------------------------------------------
ep(71, "long-wrenches", "Why Wrenches Have Long Handles", "Why do wrenches have long handles?", "seesaw", dict(wl=6, dl=0.12, wr=1.5, dr=0.25), dict(wl=6, dl=0.12, wr=1.5, dr=0.75),
   "A longer handle gives the same push more turning effect, so a stuck bolt turns with less force.",
   ["A tight bolt, and a short wrench. No luck.", "Short handles can't beat it.", "Bob grips a much longer wrench.", "Longer arm, more turning force.",
    "Same push, same bolt, two handles.", "The short wrench stalls; the long wrench turns it.", "Long handles multiply force.", "Go long, turn easy."])
ep(72, "bottle-openers", "How Bottle Openers Work", "How does a bottle opener work?", "seesaw", dict(wl=3, dl=0.15, wr=1, dr=0.25), dict(wl=3, dl=0.15, wr=1, dr=0.7),
   "A bottle opener is a lever: a longer handle multiplies the push of a hand into enough force to lift the cap.",
   ["A stubborn cap, and a very short opener.", "The cap won't budge.", "Luna uses a longer opener instead.", "A longer lever helps.",
    "Same hand push, two opener lengths.", "The short one fails; the long one pops it.", "Levers multiply your push.", "Lever up."])
ep(73, "nutcrackers", "Why Nutcrackers Have Long Arms", "Why do nutcrackers have long arms?", "seesaw", dict(wl=4, dl=0.12, wr=1.2, dr=0.25), dict(wl=4, dl=0.12, wr=1.2, dr=0.85),
   "Long cracker arms act as levers, turning a gentle squeeze into a strong crushing force near the pivot.",
   ["A hard nut, and short cracker arms.", "A weak squeeze won't crack it.", "Max picks a cracker with long arms.", "Long arms multiply squeeze.",
    "Same hand, same nut, two crackers.", "Short arms stall; long arms crack it open.", "Long arms, strong squeeze.", "Crack with leverage."])
ep(74, "long-oars", "Why Oars Are Long", "Why are oars so long?", "seesaw", dict(wl=4, dl=0.2, wr=1.5, dr=0.35), dict(wl=4, dl=0.2, wr=1.5, dr=0.9),
   "A longer oar acts as a longer lever arm for the rower's pull, giving each stroke more turning effect.",
   ["A heavy boat, and a very short oar.", "Short oars give weak strokes.", "Luna fits a much longer oar.", "Long oars give more leverage.",
    "Same push, same boat, two oars.", "The short oar barely moves it; the long oar pulls.", "Long oars, big strokes.", "Row with leverage."])
ep(75, "pivot-near-load", "Where a Lever Should Pivot", "Where should a lever pivot sit?", "seesaw", dict(wl=4, dl=0.55, wr=1.5, dr=0.5), dict(wl=4, dl=0.15, wr=1.5, dr=0.5),
   "Placing the pivot close to the load shortens the load's arm, so the same push can lift a heavier load.",
   ["A heavy rock, and the pivot far from it.", "The rock won't lift.", "Bob slides the pivot close to the rock.", "Short load arm, easy lift.",
    "Same rock, same push, different pivot.", "A far pivot fails; a near pivot lifts the rock.", "Pivot near the load.", "Place the pivot well."])
ep(76, "heavy-sit-closer", "Why Heavy Kids Sit Closer", "Who sits closer on a seesaw?", "seesaw", dict(wl=2.5, dl=0.7, wr=1, dr=0.7), dict(wl=2.5, dl=0.28, wr=1, dr=0.7),
   "A seesaw balances when weight times distance matches on both sides, so the heavier rider sits nearer the pivot.",
   ["A heavy box and a light box, same distance.", "The heavy box drops down.", "Max slides the heavy box inward.", "Closer means less turning.",
    "Heavy sits near the pivot.", "Now heavy and light balance level.", "Weight times distance matters.", "Balance with distance."])
# ---- step ----------------------------------------------------------------------------------------------------------------
ep(77, "wheelchair-wheels", "Why Wheelchair Wheels Are Big", "Why are wheelchair wheels big?", "step", dict(r=0.1, step=0.2), dict(r=0.35, step=0.2),
   "A larger wheel meets a kerb at a gentler angle, so it can roll up over it where a small wheel is blocked.",
   ["A small wheel hits a kerb and stops.", "Small wheels can't climb kerbs.", "Luna fits a much bigger wheel.", "Big wheels climb gently.",
    "Same kerb, two wheel sizes.", "The small wheel stalls; the big wheel rolls up.", "Big wheels beat kerbs.", "Roll bigger."])
ep(78, "mountain-bike-wheels", "Why Mountain Bikes Have Big Wheels", "Why do mountain bikes run big wheels?", "step", dict(r=0.14, step=0.3), dict(r=0.4, step=0.3),
   "Bigger wheels roll over rocks and roots that would block small wheels, which suits rough trails.",
   ["A small wheel meets a rock. It stops.", "Rocks block small wheels.", "Bob brings a big mountain wheel.", "Big wheels roll over rocks.",
    "Same rock, small wheel versus big wheel.", "The small wheel jams; the big wheel rolls over.", "Bigger wheels, rougher trails.", "Go big, roll over."])
ep(79, "skateboard-cracks", "Why Skateboards Hate Cracks", "Why do skateboards stop at cracks?", "step", dict(r=0.06, step=0.12), dict(r=0.22, step=0.12),
   "A small wheel meets even a small edge at a steep angle and gets stuck; a larger wheel rolls over it.",
   ["A tiny wheel meets a crack in the road.", "It hits and stops dead.", "Max tries a bigger wheel.", "Bigger wheels glide over.",
    "Same crack, two wheel sizes.", "The tiny wheel stops; the larger wheel rolls on.", "Small wheels hate cracks.", "Size beats cracks."])
ep(80, "monster-truck-wheels", "Why Monster Trucks Have Huge Wheels", "Why do monster trucks have huge wheels?", "step", dict(r=0.2, step=0.45), dict(r=0.55, step=0.45),
   "A wheel taller than an obstacle can roll over it, which is why monster trucks use giant wheels.",
   ["A normal wheel meets a very tall step.", "It hits the step and stops.", "Luna brings a monster wheel.", "Giant wheels climb tall obstacles.",
    "Same step, normal wheel versus monster wheel.", "The normal wheel is blocked; the monster rolls over.", "Big enough, anything climbs.", "Climb with size."])
# ---- column --------------------------------------------------------------------------------------------------------------
ep(81, "short-legs", "Why Short Legs Are Sturdy", "Why are short legs sturdier?", "column", dict(H=1.25, w=0.1), dict(H=0.65, w=0.1),
   "For the same thickness, a shorter post is much harder to buckle than a tall one.",
   ["A tall, slim post holds a heavy weight.", "It bows out sideways.", "Bob cuts the next post short.", "Short posts can't bow much.",
    "Same width, same weight, two heights.", "The tall post bows; the short one stays straight.", "Short posts carry more.", "Cut it short."])
ep(82, "thick-legs", "Why Thicker Legs Carry More", "Why do thicker legs carry more?", "column", dict(H=1.0, w=0.06), dict(H=1.0, w=0.18),
   "A thicker post resists sideways bowing much better than a slim one of the same height.",
   ["A pencil-thin post takes a heavy load.", "It starts to bend.", "Luna builds a much thicker post.", "Thick posts resist bending.",
    "Same height, same load, two widths.", "The thin post buckles; the thick post stands firm.", "Thickness adds strength.", "Thicker is stronger."])
ep(83, "temple-pillars", "Why Temple Pillars Are Wide", "Why are temple pillars so wide?", "column", dict(H=1.1, w=0.08), dict(H=1.1, w=0.22),
   "Wide pillars resist buckling under the heavy stone they carry, much better than slender ones.",
   ["A slender pillar carries a heavy roof stone.", "It bows under the weight.", "Max builds a wide pillar instead.", "Wide pillars stay straight.",
    "Same height, same stone, two widths.", "The slim pillar bends; the wide pillar holds firm.", "Width fights buckling.", "Wide pillars last."])
ep(84, "tent-poles", "Why Long Tent Poles Bend", "Why do long tent poles bend?", "column", dict(H=1.3, w=0.05), dict(H=0.8, w=0.05),
   "Long, thin poles bow sideways under a push from the ends far more easily than short ones.",
   ["A long thin pole is pushed from above.", "It bows out sideways.", "Bob uses a much shorter pole.", "Short poles bow less.",
    "Same thickness, same push, two lengths.", "The long pole bends; the short pole stays straight.", "Long and thin buckles.", "Short stays straight."])
ep(85, "steel-roof-posts", "Why Steel Posts Hold Roofs", "Why are roof posts made of steel?", "column", dict(H=1.2, w=0.09, E=1.0), dict(H=1.2, w=0.09, E=8.0, steel=True),
   "A stiffer material such as steel resists bowing better than wood of the same size.",
   ["A wooden post under a heavy roof load.", "It bows out sideways.", "Luna swaps in a steel post.", "Steel resists bowing.",
    "Same size, wood versus steel.", "The wood bows; the steel stays straight.", "Stiffer material, less bending.", "Choose steel."])
# ---- drop / float / wall / expand / dam ----------------------------------------------------------------------------------
ep(86, "soft-mattresses", "Why Mattresses Are Soft", "Why are mattresses soft?", "drop", _HARD, _SPRING,
   "A soft surface gives way slowly, stretching the stopping time and lowering the force of a fall.",
   ["An egg drops onto a hard pad. Crack.", "Hard stops are harsh.", "Luna drops the next one on a spring.", "Soft surfaces take time.",
    "Same egg, same height, hard versus soft.", "The hard pad cracks it; the soft one saves it.", "Soft stops are gentle.", "Soft saves eggs."])
ep(87, "airbags", "How Airbags Protect Us", "How do airbags protect us?", "drop", _HARD, _SPRING,
   "A cushion spreads the stop over more time, so the peak force on whatever it protects is lower.",
   ["A sudden hard stop is rough on an egg.", "It cracks in an instant.", "Max adds a soft, giving cushion.", "Cushions slow the stop.",
    "Same drop, hard stop versus cushion.", "Hard stop: cracked. Cushion: safe and sound.", "Slow the stop.", "Cushion every crash."])
ep(88, "life-jackets", "Why Life Jackets Float", "Why do life jackets float?", "float", _BLOCK, _HULL,
   "A wide, air-filled shape pushes aside much more water than its weight in a compact block, so it floats.",
   ["A solid block of heavy stuff sinks fast.", "Not enough water gets pushed aside.", "Bob uses a wide, hollow shape.", "More shape, more lift.",
    "Same stuff, compact block versus wide shape.", "The block sinks; the wide shape floats.", "Spread out to float.", "Float with shape."])
ep(89, "canoes", "Why Canoes Carry People", "Why can a canoe carry people?", "float", _BLOCK, _HULL,
   "A hollow hull displaces a large weight of water, so it can carry cargo without sinking.",
   ["A small solid block sinks with its load.", "It can't push enough water aside.", "Luna hollows it into a canoe shape.", "A big hull displaces more.",
    "Same wood, one block, one canoe.", "The block goes under; the canoe floats with cargo.", "Hollow hulls carry more.", "Hollow and afloat."])
ep(90, "overlap-bricks", "Why Bricks Overlap", "Why do bricks overlap?", "wall", _ALIGN, _BOND,
   "Overlapping bricks share a push across the wall instead of letting it split along one straight seam.",
   ["A wall with straight, aligned joints. Push.", "It splits along the seam.", "Max lays the bricks overlapped.", "Overlap spreads the load.",
    "Same push on both walls.", "The aligned wall splits; the overlapped wall holds.", "Overlap beats alignment.", "Overlap for strength."])
ep(91, "road-joints", "Why Concrete Roads Have Joints", "Why do roads have cut joints?", "expand", dict(gap=0.0), dict(gap=0.22),
   "Concrete grows slightly in heat, so small joints give it room to expand instead of buckling.",
   ["A hot day, and the slabs grow longer.", "Tight slabs push against each other.", "Luna leaves a small gap between them.", "Gaps absorb the growth.",
    "Same heat, tight versus gapped.", "Tight slabs buckle up; gapped slabs stay flat.", "Leave room for growth.", "Gaps keep roads flat."])
ep(92, "bridge-joints", "Why Bridges Have Expansion Joints", "Why do bridges have toothy joints?", "expand", dict(gap=0.0), dict(gap=0.22),
   "Bridge decks lengthen in the sun, so expansion joints let them stretch without pushing against each other.",
   ["A hot sun heats the bridge steel.", "It stretches, with nowhere to go.", "Bob leaves a gap in the deck.", "The gap takes the stretch.",
    "Same sun on both decks.", "No gap: it bows up. Gap: it stays level.", "Let steel stretch freely.", "Make room."])
ep(93, "sandbag-walls", "Why Sandbag Walls Are Wide", "Why do sandbag walls widen below?", "dam", {}, {"wide": True},
   "Water pushes hardest at the bottom, so a flood wall needs to be widest there.",
   ["A thin wall, and the flood keeps rising.", "Deep water pushes hard at the bottom.", "Luna builds wide at the base.", "A wide base resists the push.",
    "Same flood, thin wall versus wide base.", "The thin wall leans over; the wide one holds.", "Wide below, safe above.", "Build wide below."])
# ---- truss (triangle bracing) ---------------------------------------------------------------------------------------------
ep(94, "triangles-strong", "Why Triangles Are Strong", "Why are triangles so strong?", "truss", _PLAIN, _BRACE,
   "A square frame can fold sideways at its corners, but a triangle cannot change shape without bending its sides, so bracing with a diagonal makes a frame rigid.",
   ["A square frame, and a sideways push.", "It leans over and folds.", "Max adds one diagonal brace.", "Two triangles can't fold.",
    "Same frame, same push, one extra brace.", "The square collapses sideways; the braced frame holds.", "Triangles lock the shape.", "Brace it, triangle it."])
ep(95, "gate-diagonals", "Why Gates Have A Diagonal", "Why do gates have a diagonal?", "truss", _PLAIN, _BRACE,
   "A diagonal board turns a gate frame into triangles, which stops it racking into a parallelogram.",
   ["A plain gate frame. Push from the side.", "It slumps into a parallelogram.", "Luna fits a diagonal board.", "The diagonal stops slumping.",
    "Same gate, same push, with and without.", "The plain frame folds; the braced gate stays square.", "Diagonals keep gates square.", "Cross it, keep it."])
ep(96, "bridge-triangles", "Why Bridges Use Triangles", "Why do bridges use triangles?", "truss", _PLAIN, _BRACE,
   "Triangulated frames keep their shape under load, so bridge trusses are built from triangles.",
   ["A square-framed bridge section takes a sideways push.", "Square corners just fold.", "Bob braces it into triangles.", "Triangles keep their shape.",
    "Same push on both frames.", "The square leans over; the triangle frame stays rigid.", "Triangles carry the load.", "Triangulate!"])
ep(97, "roof-trusses", "Why Roofs Have Trusses", "Why do roofs have trusses?", "truss", _PLAIN, _BRACE,
   "Roof trusses are triangles that stay rigid under wind and weight, while a plain square frame would rack sideways.",
   ["A square roof frame, and the wind pushes.", "It racks over sideways.", "Max adds braces to make triangles.", "Triangles can't rack.",
    "Same wind, same frame, with braces or without.", "Unbraced leans over; the braced frame stands firm.", "Roofs need triangles.", "Truss it up."])
ep(98, "crane-triangles", "Why Cranes Are Full Of Triangles", "Why are cranes full of triangles?", "truss", _PLAIN, _BRACE,
   "A tall frame made of triangles keeps its shape under side loads, which is why crane towers are lattices of diagonals.",
   ["A tall square frame leans in the wind.", "Squares fold when pushed.", "Luna fills it with diagonals.", "Diagonals form triangles.",
    "Same push, same frame, two designs.", "The square folds; the triangle frame stays upright.", "Triangles make cranes stiff.", "Brace for height."])
ep(99, "bike-frames", "Why Bike Frames Use Triangles", "Why are bike frames triangles?", "truss", _PLAIN, _BRACE,
   "A frame made of triangles resists twisting and swaying under a sideways push far better than a four-sided frame.",
   ["A square frame, pushed from the side.", "It twists out of shape.", "Bob adds a diagonal tube.", "A triangle holds its shape.",
    "Same push on both frames.", "The square sways; the braced frame stays rigid.", "Triangles stop wobble.", "Triangle your frame."])
ep(100, "shelf-back-braces", "Why Shelves Need A Back Brace", "Why do shelves wobble sideways?", "truss", _PLAIN, _BRACE,
   "A diagonal brace or a rigid back panel stops a shelf frame from racking sideways.",
   ["A bookshelf with no back. Push sideways.", "It racks and wobbles.", "Luna adds one diagonal brace.", "Braces stop the racking.",
    "Same push, same shelf, with a brace.", "No brace, it folds; with a brace, it stays.", "Add a diagonal.", "Brace for the win."])
ep(101, "corner-plates", "Why Corner Plates Help", "Do corner plates stiffen frames?", "truss", _PLAIN, {"stiff": 0.6},
   "Stiff corner plates make a square frame resist racking, though a diagonal brace is still the stronger fix.",
   ["A plain square frame, pushed sideways.", "The corners just pivot.", "Max adds stiff plates at the corners.", "Plates resist the pivot.",
    "Same push, plain corners versus plates.", "The plain frame folds a lot; the plated one barely.", "Stiff corners help.", "Plate the corners."])
ep(102, "ladder-braces", "Why Ladders Get Cross Braces", "Why do ladders get cross braces?", "truss", _PLAIN, _BRACE,
   "A cross brace makes triangles in a ladder frame, which stops it from swaying and twisting sideways.",
   ["A tall ladder frame, pushed from the side.", "It sways and twists.", "Bob adds a cross brace.", "A triangle can't twist.",
    "Same push, same ladder, two builds.", "The plain frame folds; the braced one stays rigid.", "Braces keep ladders safe.", "Brace it, climb safe."])
# ---- arch ------------------------------------------------------------------------------------------------------------------
ep(103, "arches-hold", "Why Arches Hold Heavy Loads", "Why can arches hold so much?", "arch", _PLAIN, _ARCHB,
   "An arch turns a downward load into squeezing along the curve, and stone is very strong when squeezed, whereas a flat span of stones just bends and drops.",
   ["A flat stone span, and a heavy crate.", "The middle drops through.", "Luna builds the stones into an arch.", "Arches squeeze, not bend.",
    "Same stones, same crate, flat versus arch.", "The flat span fails; the arch stands firm.", "Arches turn loads into squeezing.", "Arch up, stand strong."])
ep(104, "old-bridges", "Why Old Bridges Are Arched", "Why are old stone bridges arched?", "arch", _PLAIN, _ARCHB,
   "Stone resists squeezing well but bends poorly, so builders shaped it into arches that keep it squeezed.",
   ["A flat stone slab bridge, with a heavy load.", "The slab sags and fails.", "Max shapes the stones into an arch.", "Stone loves squeezing.",
    "Same stones, same load, two shapes.", "Flat stones drop; the arch holds the crate.", "Arches suit stone.", "Arches last."])
ep(105, "arched-doorways", "Why Old Doorways Were Arched", "Why were old doorways arched?", "arch", _PLAIN, _ARCHB,
   "A curved top lets stone carry the wall above it by squeezing, where a flat top would bend and crack.",
   ["A stone doorway with a flat top.", "The top drops in the middle.", "Bob builds a curved top instead.", "The curve carries the weight.",
    "Same stone, same load, flat versus curved.", "Flat falls in; the curved top holds.", "Curves carry weight.", "Curve it."])
ep(106, "aqueducts", "Why Aqueducts Use Arches", "How did aqueducts span valleys?", "arch", _PLAIN, _ARCHB,
   "Arches let stone span wide gaps by squeezing, so aqueducts used rows of arches to cross valleys.",
   ["A flat stone span must carry a heavy channel.", "It drops in the middle.", "Luna shapes it as an arch.", "Arches reach farther.",
    "Same stones, same load, two designs.", "The flat span fails; the arch carries the load.", "Arches span wide gaps.", "Arches reach far."])
ep(107, "stone-bridges-last", "Why Stone Bridges Last", "Why do stone bridges last centuries?", "arch", _PLAIN, _ARCHB,
   "In an arch the stones squeeze each other tight, which stone resists well, so well-built arches can last for centuries.",
   ["A flat stone beam takes a heavy crate.", "It drops through the middle.", "Max builds an arch from the stones.", "Stones squeeze each other tight.",
    "Same stones, same crate, two shapes.", "Flat stones fall; the arch stays up for ages.", "Squeezing keeps arches firm.", "Arches stand forever."])
ep(108, "tunnel-roofs", "Why Tunnel Roofs Are Curved", "Why are tunnel roofs curved?", "arch", _PLAIN, _ARCHB,
   "A curved roof carries the weight above it by squeezing along the curve instead of bending like a flat roof.",
   ["A flat roof over a gap, with earth on top.", "The roof sags and cracks.", "Bob curves the roof into an arch.", "A curve spreads the load.",
    "Same stones, same weight above, two roofs.", "The flat roof drops; the curved roof holds.", "Curved roofs resist squeezing.", "Curve to carry."])
ep(109, "cathedral-arches", "Why Cathedrals Have Arches", "Why do cathedrals use arches?", "arch", _PLAIN, _ARCHB,
   "Arches let builders open wide spaces in stone walls without a flat lintel that would bend and crack.",
   ["A stone lintel spans a wide opening.", "The middle sags and cracks.", "Luna builds the opening as an arch.", "Arches span wide spaces.",
    "Same stone, same load, two shapes.", "Flat drops; the arch holds the heavy weight.", "Arches open wide spaces.", "Arch it open."])
ep(110, "wedge-stones", "What Holds an Arch Together", "What holds an arch together?", "arch", _PLAIN, _ARCHB,
   "Wedge-shaped stones push on each other along the curve, locking the arch in place under load.",
   ["A flat span of blocks takes heavy weight.", "The blocks slip down.", "Max wedges the blocks into an arch.", "Wedges lock in place.",
    "Same blocks, same crate, flat versus arch.", "The flat span slips; the wedged arch locks tight.", "Wedge shapes lock together.", "Lock it in."])
ep(111, "curved-shells", "Why Curved Shells Are Strong", "Why are curved shells strong?", "arch", _PLAIN, _ARCHB,
   "A curved shape carries load through squeezing along the curve, which is much stronger than bending a flat piece.",
   ["A flat top carries a heavy crate and sags.", "Flat things bend under weight.", "Bob curves the same stones upward.", "Curves turn bending into squeezing.",
    "Same stones, same crate, flat versus curved.", "The flat span drops; the curved span holds firm.", "Curves are strong.", "Curve for strength."])
# ---- ramp ------------------------------------------------------------------------------------------------------------------
ep(112, "ramps-ease-lifting", "Why Ramps Make Lifting Easy", "Why do ramps make lifting easy?", "ramp", dict(h=0.4, len=0.6), dict(h=0.4, len=1.0),
   "A longer, gentler ramp needs less push to raise a load by the same height, because the effort is spread over more distance.",
   ["A heavy crate, and a short, steep ramp.", "Pushing up it takes a lot.", "Luna builds a longer, gentler ramp.", "Gentle slopes need less push.",
    "Same crate, same height, two slopes.", "Steep needs a big push; gentle needs far less.", "Longer ramp, less effort.", "Trade distance for effort."])
ep(113, "zigzag-roads", "Why Mountain Roads Zigzag", "Why do mountain roads zigzag?", "ramp", dict(h=0.4, len=0.6), dict(h=0.4, len=1.0),
   "A zigzag road climbs the same height over a longer path, so each part is gentler and easier to climb.",
   ["A steep straight climb for a heavy crate.", "It takes a huge push.", "Bob makes the climb longer and gentler.", "Longer path, easier slope.",
    "Same height gained, two routes.", "The steep route needs more push; the long one, less.", "Zigzags soften slopes.", "Go long, climb easy."])
ep(114, "wheelchair-ramps", "Why Wheelchair Ramps Are Long", "Why are wheelchair ramps so long?", "ramp", dict(h=0.4, len=0.6), dict(h=0.4, len=1.0),
   "A long ramp keeps the slope gentle, so the same rise needs much less push.",
   ["A short, steep ramp up to a door.", "It's very hard to push up.", "Luna stretches the ramp out longer.", "Longer ramps mean gentler slopes.",
    "Same door height, two ramp lengths.", "Steep is a struggle; the long ramp is easy.", "Gentle slopes are accessible.", "Long ramps, easy access."])
ep(115, "loading-ramps", "Why Loading Ramps Are Long", "Why are loading ramps long?", "ramp", dict(h=0.5, len=0.7), dict(h=0.5, len=1.1),
   "A longer loading ramp lowers the slope, so heavy goods can be pushed up with less force.",
   ["A heavy crate, a tall truck, a short ramp.", "Hard to push up.", "Max uses a much longer ramp.", "More length, less slope.",
    "Same truck height, two ramps.", "Short: big push. Long: a much smaller push.", "Distance buys effort.", "Long ramp, easy load."])
ep(116, "screws-are-ramps", "Why Screws Are Ramps In Disguise", "Why are screws just ramps?", "ramp", dict(h=0.4, len=0.6), dict(h=0.4, len=1.0),
   "A screw thread is a long, gentle ramp wrapped around a shaft, trading many turns of distance for a small effort.",
   ["A steep ramp lifts a crate. Hard work.", "A big push for a small rise.", "Luna stretches the slope out gentler.", "Screw threads are long ramps.",
    "Same rise, steep slope versus gentle slope.", "The steep slope needs more push; the gentle one, less.", "Threads are wrapped ramps.", "Ramps in disguise."])
ep(117, "gentle-driveways", "Why Driveways Slope Gently", "Why do driveways slope gently?", "ramp", dict(h=0.4, len=0.55), dict(h=0.4, len=1.0),
   "A gentle slope needs less push to climb than a steep one over the same height.",
   ["A steep drive, and a heavy crate to move.", "Pushing up is exhausting.", "Bob builds a gentle, longer drive.", "Gentle slopes cost less effort.",
    "Same height, two lengths.", "The steep drive is tough; the gentle one is easy.", "Gentle slopes save effort.", "Slow slopes, easy pushes."])
ep(118, "pyramid-ramps", "How Ramps Built Pyramids", "How did ramps build pyramids?", "ramp", dict(h=0.5, len=0.7), dict(h=0.5, len=1.1),
   "Builders probably used long ramps to raise heavy blocks, because a gentle slope needs far less force than lifting straight up.",
   ["A heavy block, and a steep ramp. Too hard.", "One steep pull wastes effort.", "Max lays a much longer ramp.", "Long ramps cut the effort.",
    "Same block, same height, steep versus long.", "The steep ramp is brutal; the long ramp is manageable.", "Builders used long ramps.", "Long ramps, big blocks."])
ep(119, "gentle-slopes", "Why Beginner Ramps Are Gentle", "Why are beginner ramps gentle?", "ramp", dict(h=0.4, len=0.6), dict(h=0.4, len=1.0),
   "Over the same rise, a flatter ramp needs much less force than a steep one.",
   ["A steep ramp for a heavy crate.", "It takes a huge push.", "Luna builds a longer, flatter ramp.", "Flatter slopes are easier.",
    "Same rise, two slopes.", "Steep needs a big push; flatter needs far less.", "Flatter means easier.", "Slope it gently."])
ep(120, "shape-beats-size", "Why Shape Beats Size", "Can shape beat size?", "arch", _PLAIN, _ARCHB,
   "The same stones carry far more load when shaped into an arch than when laid flat, because shape decides how a load is carried.",
   ["A flat span fails under a heavy crate.", "Same stones, different shape ahead.", "Luna shapes them into an arch.", "Shape, not size, makes strength.",
    "Same stones, same crate, flat versus arch.", "The flat span falls; the arch holds the load.", "Shape beats size.", "Think shape first."])

validate()
