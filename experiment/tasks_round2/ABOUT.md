# Blind task set u01-u12: author's notes (contains the answers; keep away from anyone being tested or running the test)

Shared code: `blib.py` (scene building), `glib.py` (grading). `check.sh TASK SCRIPT...` grades any edit script. `validate.sh` is the required check;
`validate.sh extra` also runs `x*.py` (unusual but right, must pass) and `n*.py` (half-done, must fail).

How grading works: both files are opened, and at several frames (and after "pokes": a parent shoved, a control property set) every render-visible
item, collection and geometry-nodes instances included, is reduced to world-space bounds, area centre, spread, area and materials. Items match by
name first and then by appearance, so renames, copies, made-real instances and mesh-versus-object edits do not matter. Helper objects (not rendered)
are ignored. Tolerance is the larger of 1 mm and 0.1% of the scene size. An object newly hidden in the viewport but still rendering counts as damage.

| task | scene | trap |
|---|---|---|
| u01 | airport baggage hall, animated | The rail is a curve object that is also the Follow Path target of the suitcases and the Curve modifier object of the belt; its curve data is shared with carousel A. |
| u02 | observatory, animated, driver chain | Console -> dome turn -> shutter -> observing platform height and wall lamps. The shutter also has a Limit Location at 1.6 m. |
| u03 | quarry diggers, armature, animated | Armature data and stick mesh are shared with the parked digger; bone parenting is relative to the bone tail; the bucket bone is connected. |
| u04 | model railway, 1 unit = 1 mm | The post ("Cube.007") is the instance source for two fences, one through an Object Info node and one through a modifier input, scale included; the lantern is vertex-parented to it. |
| u05 | apartment street front | One hidden cutter ("Cylinder.014") with an Array makes the round openings of all three floors, in both the brick wall and the lining. |
| u06 | library reading room | No trap. Multi-part. |
| u07 | balloon festival, animated | Envelope mesh shared with the blue balloon; shape keys with a driven key; animated object scale overwrites a scale edit; basket is a child; pennant is vertex-parented to the crown. |
| u08 | canal lock, animated | A carriage on the winch is the WORLD-space input of a Transformation constraint on one gate leaf (the other copies it), and its distance to a bollard drives the paddle -> water -> boat. Nothing looks wrong at frame 1. |
| u09 | newsroom | Desks are collection instances with a nested monitor collection, also used by the wall displays; library is in centimetres and excluded from the view layer; delta locations mean the `location` values point at the wrong desk. Multi-part. |
| u10 | street market | No trap (the van is parked at an angle, so "turn by" is not "set to"). |
| u11 | aircraft hangar, animated | Both cowlings are one object with a Mirror modifier; the ladder is the Array offset object of the row of floor studs. Multi-part. |
| u12 | space station, animated | The crew and cargo capsules share one action and slot; the dish copies rotation from "Null.004", which three helical antennas also copy; the relay satellite and the ring both move. Multi-part. |

What naive.py gets wrong: u01 lifts the suitcases too. u02 platform overshoots the gallery and lamps go negative. u03 alters the parked digger.
u04 fence posts grow. u05 the other two floors' openings move. u06 leaves a loose cushion. u07 the scale edit is lost on the next frame.
u08 the gates never open, the water never rises. u09 every desk changes. u10 sets 180 instead of adding it. u11 both cowlings turn orange and the studs skew.
u12 the cargo capsule is retimed and the antennas swing away from Earth.

Judgement calls
- u02: the platform following the shutter further is treated as damage, because it is level with a fixed gallery when the shutter is open. Part-open shutter positions are accepted anywhere from the old to beyond the new curve. Baking the shutter to keyframes fails, since the console no longer moves it.
- u03: the extra length may be spread evenly or added at the far part of the stick. Growth in thickness fails.
- u04: even stretch or a longer shaft with the same cap are both accepted.
- u05: glass, trim and hood are children of the frame. Openings are tested by casting rays through both walls.
- u06, u11: colours are accepted read either as linear or as sRGB values.
- u07: height is exact once fully inflated; while part-inflated 4% to 40% taller is accepted. The pennant should stay on the crown.
- u08: the whole assembly must shift 1.5 m; gates, water and boat must play exactly as before, also when the carriage is moved by hand.
- u09: neck and foot may be lifted, left, or stretched, provided the screen is 150 mm higher.
- u10: the turn may be about the van's origin or its footprint centre.
- u12: any easing is accepted for the capsule provided it arrives at 90 and not before 84. The dish may be constrained or baked, any roll, within 2.5 degrees.
- Drivers that need full Python are not evaluated by a factory-startup Blender, in the editing session or in the grader.
