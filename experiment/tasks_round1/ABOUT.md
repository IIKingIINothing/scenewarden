# Blind graders for t01-t12

SPOILERS: the team being tested must not read this file.

## How grading works
`grade.py` (each uses `lib/gradelib.py`; keep `lib/` next to the task folders or at /srv/blind/lib) opens the original,
performs its own correct reference edit in memory, and compares the candidate with it in the *evaluated* scene:
- at several frames: every visible mesh, collection instance, lamp and camera (world vertices, look of the materials,
  viewport and render visibility), positions of helper empties, active camera, frame range, fps, units;
- in *probes*: the same parent / property / hook is moved in both files and the same things have to follow.
Parts the request is about are compared as surfaces, so names, object division, topology and technique are free.
Tolerance 1.25 mm. Objects may be renamed or replaced if they look identical. Leftover data-blocks, new empties, new
unused cameras, hidden objects, playhead, selection, render resolution: ignored. If "done" already fails, the target
itself is not probed (its relationships are only judged once it is right).
A note starting `GRADER ERROR` means the result is void, not that the candidate failed.

`validate.sh [tasks]` rebuilds and grades everything (about 25 s, results in `out/`). `more/run.sh` runs 50-odd further
trial edits: `*_ok_*` must pass, `*_bad_*` must fail.

## Tasks
| task | scene | trap | naive |
|---|---|---|---|
| t01 | kitchen, island among wall/base units | fronts share both material and meshes with all other units | recolours the shared material: whole kitchen turns green |
| t02 | spiral stair plus straight cellar flight | the custom property driving the riser also drives the 8 cellar steps | sets the property: cellar flight stretches too |
| t03 | robot arm, animated rig | hose, inspection camera, spot and carried part are constrained to the gripper body being replaced | deletes the gripper: all four lose their target |
| t04 | stage, flying cue | moon and cloud share one action and slot (keyed z also overrides a plain move) | raises the shared keys: cloud rises too |
| t05 | tower crane | imported at 0.01 scale, Y-up, slewed jib: local units are cm and axes are turned; hook's lowest point is not its origin; ropes are stretch constraints | types metres into local channels |
| t06 | shop front, 4 windows | the windows are instances of one collection held in an excluded source collection | scales the source vase: all four grow |
| t07 | orrery, driven | pointer speed driver divides by the globe's scale; globe mesh is shared by six planets | doubles the scale: Mars pointer runs at half speed |
| t08 | bicycle, centimetre units, wheels driven | reflector is held by a Child Of on the front wheel, not a parent | duplicates and shifts: copy orbits the front wheel |
| t09 | glasshouse benches | one node group makes the slats of three benches, count not exposed | edits the shared group: all benches get 12 |
| t10 | workshop | none (ordinary parenting) | shifts every part though children already ride: lid and latches go 800 mm, handle 1200 mm |
| t11 | clock tower | none (sharing helps: all users are wanted) | edits the shared hand mesh once per hand: length compounds to 2.2 m |
| t12 | ship, rolling animation | port boat and davits carry a Mirror modifier that makes the starboard boat; hose box 2 and vent cowl 2 are parented to the locker to be removed | moves hull, deletes locker: starboard boat moves too, box and cowl stop rolling with the ship |

## Judgement calls
- all: driver expressions needing Python auto-run are not executed (as in a default Blender); simple ones and `frame` work.
- all: a new visible object, lamp, or a changed active camera or frame range counts as damage. A render-only or
  viewport-only change counts as a change. Hiding in both viewport and render counts as removal.
- all: an extra note may name `REF_...` objects: those are the grader's own stand-ins for parts the candidate may name freely.
- t01: only the base colour is judged; other surface settings of the new paint are free. Handles and end panels are not fronts.
- t02: riser_mm may end up driving the spiral, the cellar or both; what fails is no setting driving either. Hard-coding one
  flight is accepted. turn_deg must still work. Baluster knobs belong to the balusters.
- t03: any material. Hose may end, and camera/spot may aim, anywhere on the cup or flange plate; the carried part must keep
  its exact path. Re-aiming at a point well above the flange fails. Cylinder needs both caps and at least 8 sides.
- t04: wires may ride up with the flat or keep their tops lower, but must end on it. Moving "up" is judged on frames 1-120 only.
- t05: 24 m is measured horizontally from the mast axis; ropes must still follow the hook block afterwards.
- t06: widening is free from 1.0 to 1.5 times. Window 3 may stop following the shared props, but its display must still move
  as one with its empty (or a replacement parent). Loose "made real" props fail kept.
- t07: a new sphere is fine if within tolerance; the pointer keeping its original motion is required (it tracks the planet arm).
- t08: the reflector must turn with the rear wheel and move with the bike.
- t09: loose slat objects pass if they travel with the bench. 12 slats include both outermost ones.
- t10: "along the workbench" is the bench's long axis only; no sideways shift towards the vise.
- t11: stretching the whole hand, only its tip, or scaling it evenly (width up to 1.17 times) all pass. Painting only the
  front of the dials passes.
- t12: "port" is taken literally: the starboard boat must stay. Hose box and cowl must stay and keep rolling with the ship.
  Canopy and davits must still ride on the port hull (or on a common parent). Splitting or joining the boats is free.
