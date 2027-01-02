"""Episode table for kit-based episodes 021-060 (consumed by scripts/gen_kit_episodes.py).
Each entry: topic, kit parameters for side A (naive) and side B (improved), 8 narration lines (line 9 is always the sign-off).
Word budgets per line: 11,8,8,6,8,10,6,5. Physics is qualitative; claim_check says so."""
CLAIM = "Qualitative demonstration of a real engineering principle; not a design rule or load rating."
KITS = {  # kit -> (location, props, sfx)
    "beam": ("Build Yard — load test bench", ["two supports", "plank", "heavy crate"], "creak"),
    "tilt": ("Build Yard — tilt table", ["tilting board", "two blocks", "red centre-of-weight dot"], "creak"),
    "seesaw": ("Build Yard — balance bench", ["pivot", "plank", "heavy box", "light box"], "clank"),
    "step": ("Build Yard — roll test", ["two wheels", "step block", "flat floor"], "clank"),
    "drop": ("Build Yard — drop test", ["egg", "hard pad", "spring pad"], "thud"),
    "float": ("Build Yard — water tanks", ["two tanks", "steel block", "wide hull"], "thud"),
    "wall": ("Build Yard — wall test", ["two brick walls", "push arrow"], "creak"),
    "column": ("Build Yard — column test", ["two columns", "heavy crate on top"], "creak"),
    "expand": ("Build Yard — heat test", ["two rail sections", "sleepers"], "creak"),
    "dam": ("Build Yard — water wall test", ["two walls", "rising water"], "thud"),
    "truss": ("Build Yard — frame push test", ["two timber frames", "push arrow"], "creak"),
    "arch": ("Build Yard — span test", ["flat stone span", "stone arch", "heavy crate"], "thud"),
    "ramp": ("Build Yard — ramp test", ["two ramps", "heavy crate", "push arrow"], "clank"),
}
EPISODES = []


def ep(n, slug, title, hook, kit, A, B, obj, lines):
    loc, props, snd = KITS[kit]
    EPISODES.append(dict(n=n, slug=slug, title=title, hook=hook, kit=kit, A=A, B=B, loc=loc, props=props, sound=snd,
                         obj=obj, claim=CLAIM, lines=lines))


# ---- beams (sag) -------------------------------------------------------------------------------------------------
ep(21, "deep-beams", "Why Deep Beams Bend Less", "Why do deep beams bend less?", "beam", dict(L=1.6, t=0.08), dict(L=1.6, t=0.2),
   "Making a beam deeper (taller) stiffens it far more than making it wider, because bending resistance grows with the cube of depth.",
   ["A thin plank, one heavy crate. Watch it sag.", "Thin wood bends a lot under load.", "Luna picks a deeper plank, same wood.",
    "Depth makes it stiff.", "Same crate on both beams.", "The thin one sags low; the deep one barely moves.", "Deeper is better than wider.", "Go deep, stay strong."])
ep(22, "short-spans", "Why Short Spans Bend Less", "Why do short spans bend less?", "beam", dict(L=1.8, t=0.1), dict(L=1.0, t=0.1),
   "Moving the supports closer together (a shorter span) greatly reduces how much a beam bends under the same load.",
   ["Two supports far apart, and the plank sags.", "A long span bends too much.", "Luna slides the supports closer together.",
    "A shorter span is stiffer.", "Same crate, same plank, different spans.", "The long span sags; the short span holds.", "Closer supports, less bending.", "Shorten the span."])
ep(23, "mid-support", "One Post Stops the Sag", "Can one post stop a sag?", "beam", dict(L=1.6, t=0.08), dict(L=1.6, t=0.08, mid=True),
   "A support under the middle of a long beam turns one long span into two short ones, which sag far less.",
   ["A long plank, and the middle sags.", "Nothing is holding up the middle.", "Bob adds a small post under it.", "Now the load has support.",
    "Same plank, same crate, one extra post.", "The plain plank sags; the supported one stays flat.", "One small post, big job.", "Support the middle."])
ep(24, "steel-vs-wood", "Why Builders Choose Steel", "Why is steel stiffer than wood?", "beam", dict(L=1.6, t=0.1, E=1.0, mat="timber"), dict(L=1.6, t=0.1, E=10.0, mat="steel"),
   "For the same size, a steel beam bends far less than a wooden one because steel is a much stiffer material.",
   ["A wooden plank under a heavy crate.", "Wood bends more than you'd like.", "Luna brings a steel bar, same size.", "Steel is far stiffer.",
    "Same size, same crate, two materials.", "The wood sags; the steel barely moves.", "Steel resists bending better.", "Pick the right material."])
ep(25, "middle-sags-most", "Why the Middle Sags Most", "Where does a beam sag most?", "beam", dict(L=1.6, t=0.1, lu=0.5), dict(L=1.6, t=0.1, lu=0.12),
   "A load placed at the middle of a beam bends it far more than the same load placed near a support.",
   ["A crate in the middle of the plank. Big sag.", "The middle bends the most.", "Max slides the crate toward a support.",
    "Near a support, it barely bends.", "Same crate, same plank, different spots.", "Centre sags a lot; near the support, almost nothing.", "Loads near supports are easier.", "Place loads wisely."])
# ---- tilt (stability / centre of weight) -------------------------------------------------------------------------------
ep(26, "narrow-tips", "Why Narrow Things Tip", "Why do narrow things tip easily?", "tilt", dict(bw=0.26, hh=0.7, com=0.5), dict(bw=0.7, hh=0.7, com=0.5),
   "A narrow base lets the centre of weight pass over the edge with only a small tilt, so narrow things tip easily.",
   ["A tall, narrow block on a tilting board.", "A small tilt, and over it goes.", "Luna sets a wide block beside it.", "Same height, wider base.",
    "Both boards tilt together.", "The narrow block falls; the wide one stays.", "Wider base, safer stand.", "Widen the base."])
ep(27, "weight-low", "Load Heavy Things Low", "Where should heavy things go?", "tilt", dict(bw=0.4, hh=0.7, com=0.8), dict(bw=0.4, hh=0.7, com=0.25),
   "Keeping the weight low lowers the centre of weight, so a structure can tilt much further before it tips.",
   ["A tall block with its weight up high.", "The red dot shows where weight sits.", "Luna moves the weight to the bottom.", "Low weight, steady block.",
    "Same block, same tilt, different weight spots.", "High weight tips; low weight stays upright.", "Keep heavy things low.", "Weight low, stand tall."])
ep(28, "race-cars-low", "Why Race Cars Sit Low", "Why do race cars sit low?", "tilt", dict(bw=0.36, hh=0.8, com=0.5), dict(bw=0.36, hh=0.3, com=0.5),
   "A low body keeps the centre of weight close to the ground, so a vehicle can lean much more before it tips.",
   ["A tall, boxy shape tips on a tilt.", "A tall shape tips easily.", "Max builds a low, flat one.", "Low shapes tip much later.",
    "Same width, two heights.", "The tall block falls; the low one holds.", "That's why race cars sit low.", "Stay low, stay safe."])
ep(29, "ship-ballast", "Why Ships Carry Ballast", "Why do ships carry ballast?", "tilt", dict(bw=0.4, hh=0.7, com=0.75, mat="white"), dict(bw=0.4, hh=0.7, com=0.22, mat="white"),
   "Heavy ballast low in a ship lowers its centre of weight, so it resists tipping over.",
   ["A tall boat shape, weight up high.", "The red dot is its centre of weight.", "Heavy ballast goes at the very bottom.", "Weight low makes it steady.",
    "Same shape, ballast high or low.", "Top-heavy tips early; bottom-heavy stays up.", "That's why ships carry ballast.", "Weight low wins."])
ep(30, "pyramids-last", "Why Pyramids Last", "Why have pyramids lasted so long?", "tilt", dict(bw=0.25, hh=0.8, com=0.5), dict(bw=0.8, hh=0.8, com=0.4),
   "A wide base with most of the mass low keeps the centre of weight well inside the base, so wide, low shapes are very stable.",
   ["A narrow tower tips with a small tilt.", "Pyramids do the opposite.", "Luna builds wide at the bottom.", "A wide base keeps balance.",
    "Both towers feel the same tilt.", "The narrow tower falls; the wide one stays.", "That's why pyramids last.", "Build wide, last long."])
# ---- seesaw (lever balance) ------------------------------------------------------------------------------------------------
ep(31, "long-crowbar", "Why Crowbars Have Long Handles", "Why do crowbars have long handles?", "seesaw", dict(wl=5, dl=0.15, wr=1.5, dr=0.3), dict(wl=5, dl=0.15, wr=1.5, dr=0.8),
   "A longer arm on the effort side gives more turning power, so the same push can move a heavier load.",
   ["A heavy rock, a short handle, and no luck.", "Short handles can't beat the rock.", "Bob slides the push farther from the pivot.", "Longer arm, more turning power.",
    "Same push, same rock, two arm lengths.", "The short arm loses; the long arm lifts the rock.", "Long handles multiply your push.", "Go long, lift more."])
ep(32, "wheelbarrow-handles", "Why Wheelbarrows Help", "Why is a wheelbarrow easy?", "seesaw", dict(wl=4, dl=0.2, wr=1.5, dr=0.35), dict(wl=4, dl=0.2, wr=1.5, dr=0.85),
   "Gripping a wheelbarrow far from the wheel gives a long lever arm, so a small lift moves a heavy load.",
   ["A heavy load, and a short handle.", "Close grips can't lift it.", "Luna slides the grip farther back.", "More distance, more lifting power.",
    "Same push, same load, different grips.", "The short grip fails; the long grip lifts.", "That's why barrow handles are long.", "Grip far, lift easy."])
ep(33, "door-handles", "Why Door Handles Sit Far Out", "Why do handles sit far out?", "seesaw", dict(wl=3, dl=0.2, wr=1.2, dr=0.3), dict(wl=3, dl=0.2, wr=1.2, dr=0.8),
   "Pushing far from the hinge gives more turning effect than pushing near it, so handles sit at the far edge of a door.",
   ["A heavy door, and a push near the hinge.", "Close to the hinge, it barely moves.", "Max pushes far from the hinge instead.", "Far from the pivot, easier turning.",
    "Same push, two distances.", "The near push loses; the far push wins.", "That's why handles sit far out.", "Push far, turn easy."])
ep(34, "scissor-handles", "Why Scissors Have Long Handles", "Why do scissors have long handles?", "seesaw", dict(wl=4, dl=0.15, wr=1.5, dr=0.25), dict(wl=4, dl=0.15, wr=1.5, dr=0.8),
   "Long handles act as long lever arms, multiplying the squeeze of a hand into a stronger cutting force.",
   ["Thick card, and short scissor handles.", "Short handles make cutting hard.", "Luna switches to long handles.", "More arm, more squeeze.",
    "Same hand push, different handle length.", "Short handles stall; long handles cut through.", "Long handles multiply your squeeze.", "Long arms, strong cuts."])
ep(35, "balance-seesaw", "How to Balance a Seesaw", "How do you balance a seesaw?", "seesaw", dict(wl=3, dl=0.8, wr=1, dr=0.8), dict(wl=3, dl=0.27, wr=1, dr=0.8),
   "A seesaw balances when weight times distance is equal on both sides, so a heavier load must sit closer to the pivot.",
   ["A heavy box and a light box, same distance.", "The heavy side drops straight down.", "Bob slides the heavy box closer in.", "Closer means less turning power.",
    "Heavy weight sits near the pivot.", "Now the heavy and the light balance level.", "Balance weight with distance.", "Trade weight for distance."])
# ---- step (wheel size over a bump) -----------------------------------------------------------------------------------------
ep(36, "big-wheels-bumps", "Why Big Wheels Roll Over Bumps", "Why do big wheels beat bumps?", "step", dict(r=0.12, step=0.22), dict(r=0.38, step=0.22),
   "A wheel larger than the bump meets the step at a gentler angle, so it rolls over instead of getting stuck.",
   ["A small wheel meets a step. Stuck.", "Small wheels can't climb steps.", "Luna brings a much bigger wheel.", "Big wheels meet steps gently.",
    "Same step, two wheel sizes.", "The small wheel stops; the big wheel rolls over.", "Big wheels glide over bumps.", "Go big, roll on."])
ep(37, "cart-wheels", "Why Carts Have Big Wheels", "Why do carts have big wheels?", "step", dict(r=0.15, step=0.25), dict(r=0.4, step=0.25),
   "Larger wheels roll over obstacles that stop small wheels, so carts for rough ground have big wheels.",
   ["A little wheel hits a bump and halts.", "Small wheels stop at every bump.", "Bob fits big wheels to the cart.", "Big wheels climb the bump easily.",
    "Same bump, small wheel versus big wheel.", "The small wheel jams; the big wheel rolls on.", "That's why carts have big wheels.", "Big wheels, easy rides."])
ep(38, "tractor-tires", "Why Tractors Have Giant Tires", "Why do tractors have giant tires?", "step", dict(r=0.18, step=0.28), dict(r=0.45, step=0.28),
   "Giant tires roll over lumps and ruts that would stop small tires, which is why tractors use them on rough ground.",
   ["A small tire meets a muddy bump.", "It just can't get over.", "Max swaps in a giant tire.", "Giant tires roll over lumps.",
    "Same bump, two tire sizes.", "The small tire stalls; the giant one climbs over.", "That's why tractors have giant tires.", "Bigger tires, rougher ground."])
ep(39, "bike-wheels", "Why Bikes Like Big Wheels", "Why do big wheels ride smoother?", "step", dict(r=0.1, step=0.2), dict(r=0.3, step=0.2),
   "A larger wheel rises more gently over an edge, so the ride is smoother than on a very small wheel.",
   ["A tiny wheel hits a rough edge.", "Small wheels jolt and stall.", "Luna tries a larger wheel.", "Bigger wheels ride smoother.",
    "Same edge, two wheel sizes.", "The tiny wheel stops; the big wheel rolls over.", "Big wheels smooth the road.", "Go big, ride smooth."])
ep(40, "wheel-climbs-step", "Can a Wheel Climb a Step?", "Can a wheel climb a step?", "step", dict(r=0.2, step=0.3), dict(r=0.42, step=0.3),
   "A wheel taller than a step can roll up and over it, while a wheel shorter than the step is blocked by it.",
   ["Can a wheel climb a step? Not this one.", "It's too small for the step.", "Bob picks a wheel taller than the step.", "Taller than the step? It climbs.",
    "Same step, two wheels.", "The small wheel is blocked; the tall wheel climbs up.", "Wheel size beats step size.", "Roll tall, climb high."])
# ---- drop (shock absorption) ---------------------------------------------------------------------------------------------
_HARD, _SPRING = {}, {"spring": True}
ep(41, "springs-soften", "Why Springs Soften Landings", "Why do springs soften landings?", "drop", _HARD, _SPRING,
   "A spring gives way slowly, stretching out the stopping time, so the force on a landing object is much smaller than on a hard stop.",
   ["An egg drops onto a hard pad. Crack.", "Hard stops are harsh on fragile things.", "Luna adds a spring under the next one.", "A spring gives way slowly.",
    "Same egg, same height, hard pad versus spring.", "The hard pad cracks it; the spring bounces it back.", "Springs soften a sudden stop.", "Soft landings, safe eggs."])
ep(42, "helmet-foam", "Why Helmets Have Foam", "Why do helmets have foam?", "drop", _HARD, _SPRING,
   "A cushion lengthens the stopping time of an impact, which lowers the peak force on whatever it protects.",
   ["A hard hit stops in an instant.", "That sudden stop hurts the most.", "Max adds a soft, springy layer.", "Cushions stretch the stopping time.",
    "Same drop, hard pad versus cushion.", "Hard pad: the egg cracks. Cushion: it survives.", "That's why helmets have foam.", "Cushion every hit."])
ep(43, "crumple-zones", "Why Cars Have Crumple Zones", "Why do cars crumple on purpose?", "drop", _HARD, _SPRING,
   "A part that deforms during a crash makes the stop last longer, so the force on the passengers is lower.",
   ["A rigid stop, and the egg takes everything.", "Stiff stops send force straight in.", "Bob adds a part that gives way.", "Crumpling takes time and takes energy.",
    "Same hit, stiff stop versus soft stop.", "The stiff stop cracks it; the soft stop protects it.", "That's why cars crumple on purpose.", "Give way to stay safe."])
ep(44, "trampolines", "Why Trampolines Bounce", "Why do trampolines bounce us back?", "drop", _HARD, _SPRING,
   "A spring stores the energy of a landing as it compresses and releases it again, which is what makes things bounce.",
   ["Drop on a hard pad, and it just stops.", "No bounce, no cushion, no comfort.", "Luna lets it land on a spring.", "The spring squeezes, then pushes back.",
    "Same egg, same height, two landings.", "Hard pad: splat. Spring: a big bounce back.", "Springs return the energy.", "Squeeze and spring back."])
ep(45, "soft-sneakers", "Why Sneakers Are Soft", "Why are sneaker soles soft?", "drop", _HARD, _SPRING,
   "A soft, springy sole spreads each footfall over more time, which reduces the shock sent up the body.",
   ["A hard sole, and every step lands hard.", "Hard landings shake your whole body.", "Max builds a soft, springy sole.", "Soft soles slow each landing.",
    "Same drop, hard sole versus springy sole.", "The hard sole cracks it; the springy one saves it.", "That's why sneakers are soft.", "Land soft, run far."])
# ---- float ------------------------------------------------------------------------------------------------------------
_BLOCK, _HULL = {}, {"hull": True}
ep(46, "steel-ships-float", "Why Steel Ships Float", "How can a steel ship float?", "float", _BLOCK, _HULL,
   "An object floats when it pushes aside its own weight of water; a wide hull displaces far more water than a solid block of the same steel.",
   ["A solid steel block goes in water. Glug.", "It sinks right to the bottom.", "Luna shapes steel into a wide hull.", "A hull displaces lots of water.",
    "Same steel, one block, one hull.", "The block sinks; the hull floats with cargo.", "Shape beats weight on water.", "Spread out, stay up."])
ep(47, "wide-rafts", "Why Rafts Are Wide", "Why are rafts wide and flat?", "float", _BLOCK, _HULL,
   "A wide, flat shape pushes aside more water for its weight, so it floats higher than a compact shape.",
   ["A small block sinks like a stone.", "It pushes aside too little water.", "Bob spreads it into a wide raft.", "Wide shapes push more water.",
    "Same material, two shapes.", "The block sinks; the wide raft rides high.", "Wide shapes float well.", "Spread wide, stay afloat."])
ep(48, "barges", "How Barges Carry Heavy Loads", "How do barges carry huge loads?", "float", _BLOCK, _HULL,
   "A big hull pushes aside a large weight of water, so it can carry a heavy cargo and still float.",
   ["A heavy load in a small block. Splash.", "It sinks, load and all.", "Max builds a big, open barge.", "More hull, more water pushed aside.",
    "Same cargo, two carriers.", "The block sinks; the barge floats with cargo.", "Big hulls carry big loads.", "Hull big, load big."])
ep(49, "hollow-floats", "Why Hollow Things Float", "Why does an empty bottle float?", "float", _BLOCK, _HULL,
   "A hollow, air-filled shape is light for its size, so it displaces its own weight of water before it sinks far.",
   ["A solid chunk sinks right away.", "Solid things pack lots of weight.", "Luna uses a hollow, air-filled shape.", "Air keeps it light.",
    "Same size, solid versus hollow.", "The solid one sinks; the hollow one floats.", "Hollow beats heavy in water.", "Hollow floats."])
# ---- wall (bond) ------------------------------------------------------------------------------------------------------
_ALIGN, _BOND = {}, {"bond": True}
ep(50, "staggered-bricks", "Why Bricks Are Staggered", "Why are bricks laid staggered?", "wall", _ALIGN, _BOND,
   "Overlapping bricks so joints do not line up spreads a push across the wall instead of letting it split along one seam.",
   ["A wall with joints stacked in a line.", "Push it, and it splits along the joint.", "Max lays the next wall staggered.", "Each brick spans the joint below.",
    "Both walls get the same push.", "The aligned wall splits; the staggered wall holds.", "Stagger the joints.", "Overlap for strength."])
ep(51, "joints-offset", "Why Joints Never Line Up", "Why should joints never line up?", "wall", _ALIGN, _BOND,
   "A continuous vertical seam is a weak line; offsetting the joints makes every brick help carry the push.",
   ["Tall stack, joints all in one line.", "That line is a built-in weak spot.", "Luna offsets every other row.", "Brick locks onto brick.",
    "Same push on both walls.", "The straight seam breaks; the offset wall holds.", "Offset joints share the load.", "Break the line."])
ep(52, "stagger-sheets", "Why Plywood Sheets Are Staggered", "Why stagger plywood sheets?", "wall", _ALIGN, _BOND,
   "Staggering sheet seams stops a crack or weak line from running straight through the whole wall.",
   ["Two layers of sheets, seams lined up.", "One crack could run the whole way.", "Bob staggers the sheets instead.", "Seams never meet in a line.",
    "Same push, two layouts.", "The lined-up wall splits; the staggered one holds.", "Stagger the seams.", "Break the pattern."])
ep(53, "stone-walls", "How Stone Walls Stay Up", "How do stone walls stay up?", "wall", _ALIGN, _BOND,
   "Stones that overlap and interlock hold each other in place, so a push is shared rather than splitting the wall.",
   ["A wall of stones piled straight up.", "Straight stacks slide apart.", "Luna interlocks the next stones.", "Overlaps lock them together.",
    "Same push on each wall.", "The straight pile breaks; the interlocked one stays.", "Interlock to hold strong.", "Overlap, lock, last."])
# ---- column (buckling) ------------------------------------------------------------------------------------------------
ep(54, "tall-columns-thick", "Why Tall Columns Are Thick", "Why are tall columns thick?", "column", dict(H=1.0, w=0.08), dict(H=1.0, w=0.2),
   "A slender column under a heavy load can bow sideways (buckle); a thicker column resists this much better.",
   ["A thin column takes a heavy load.", "Squeezed from above, it starts to bow.", "Max builds a much thicker column.", "Thicker columns resist bowing.",
    "Same load, thin column versus thick one.", "The thin column bows; the thick one stands firm.", "Thick columns stay straight.", "Go thick, stay straight."])
ep(55, "thin-legs-buckle", "Why Thin Legs Buckle", "Why do thin legs buckle?", "column", dict(H=1.0, w=0.08), dict(H=1.0, w=0.16),
   "The thinner a support is for its length, the more easily it buckles sideways under a load.",
   ["A skinny leg holds up a heavy weight.", "Pressed from above, it bends sideways.", "Luna gives the next leg more width.", "A wider leg stays straight.",
    "Same weight, thin leg versus wide leg.", "The thin leg bows; the wide leg holds.", "Wider legs resist buckling.", "Widen your support."])
ep(56, "short-posts", "Why Short Posts Hold More", "Why do short posts hold more?", "column", dict(H=1.1, w=0.14), dict(H=0.5, w=0.14),
   "For the same thickness, a shorter post is much harder to buckle than a tall one.",
   ["A tall post, and a heavy crate on top.", "Tall posts bow out under pressure.", "Bob cuts the next post short.", "Short posts can't bow much.",
    "Same width, same load, different heights.", "The tall post bows; the short one stays straight.", "Short posts carry more.", "Short and sturdy wins."])
ep(57, "steel-columns", "Why Steel Columns Are Slim", "Why can steel columns be slim?", "column", dict(H=1.0, w=0.1, E=1.0), dict(H=1.0, w=0.1, E=8.0, steel=True),
   "A stiffer material such as steel resists buckling better than wood of the same size.",
   ["A slim wooden column under a heavy load.", "It bows out under the weight.", "Max swaps in a steel column.", "Steel resists bowing far better.",
    "Same size, wood versus steel.", "The wood bows; the steel stays straight.", "Steel columns carry big loads.", "Strong material, slim column."])
# ---- expand -------------------------------------------------------------------------------------------------------------
ep(58, "bridge-gaps", "Why Bridges Have Gaps", "Why do bridges have gaps?", "expand", dict(gap=0.0), dict(gap=0.22),
   "Steel grows slightly longer when it heats up, so builders leave small gaps that give it room to expand.",
   ["A hot day, and steel grows longer.", "With no gap, it has nowhere to go.", "Luna leaves a small gap between pieces.", "Metal grows into the gap.",
    "Same heat on both pieces.", "No gap: it buckles up. Gap: it stays flat.", "Gaps give steel room to grow.", "Leave room to grow."])
ep(59, "rail-gaps", "Why Rails Have Gaps", "Why do train rails have gaps?", "expand", dict(gap=0.0), dict(gap=0.22),
   "Rails lengthen in heat, so a small gap (or a stress-relieving joint) keeps them from pushing against each other and bowing.",
   ["A hot afternoon, and the rails glow.", "Hot metal stretches longer.", "Max sets the next rails with a gap.", "The gap soaks up the growth.",
    "Same heat on both tracks.", "The tight rails bow upward; the gapped ones stay flat.", "That's why rails have gaps.", "Room to expand."])
# ---- dam -------------------------------------------------------------------------------------------------------------------
ep(60, "thick-dams", "Why Dams Are Thick at the Bottom", "Why are dams thicker below?", "dam", {}, {"wide": True},
   "Water pressure grows with depth, so the lowest part of a dam carries the biggest push and is built the thickest.",
   ["A thin dam wall, and the water keeps rising.", "Deeper water pushes harder.", "Luna builds one thick at the bottom.", "A wide base resists the push.",
    "Same water, thin wall versus wide base.", "The thin wall leans over; the wide dam holds.", "Thick where the push is greatest.", "Build thick below."])

# word budgets per line (11,8,8,6,8,10,6,5) are enforced here
_BUDGET = [11, 8, 8, 6, 8, 10, 6, 5]


def validate():
    for _e in EPISODES:
        assert len(_e["lines"]) == 8, _e["n"]
        for _i, (_l, _b) in enumerate(zip(_e["lines"], _BUDGET), 1):
            assert len(_l.split()) <= _b, f"ep{_e['n']} line {_i} has {len(_l.split())} words (max {_b}): {_l}"
        assert len(_e["hook"].split()) <= 7, (_e["n"], _e["hook"])
    assert [e["n"] for e in EPISODES] == list(range(21, 21 + len(EPISODES)))


validate()
