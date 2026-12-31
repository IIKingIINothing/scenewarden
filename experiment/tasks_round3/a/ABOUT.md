# Tasks v01 to v12

| Task | Scene | Trap? | What naive.py gets wrong |
|---|---|---|---|
| v01 | Packing hall, two conveyors | Trap: cartons ride a hidden path (Follow Path) and only appear from frame 30 | Moves the conveyor, not the path; Line B cartons later float at the old place |
| v02 | Process plant, three reactors | Trap: the opening is cut by a hidden Boolean cutter object | Moves flange, pane and bolts, not the cutter; the hole stays behind |
| v03 | Theatre fly loft | Trap: rope ends are hooked to separate empties | Lowers batten and lamps; ropes end 1.2 m above it |
| v04 | Air spring test lab | Trap: plate is part of a mesh with an animated shape key | Edits the Basis only; the plate shrinks back when the spring is squashed |
| v05 | Dry dock, inspection drone | Trap: flight is two actions on two NLA tracks | Raises the first pass only |
| v06 | Container yard | Trap: containers are instances of one library collection, and the lorry drives off from frame 45 | Repaints the library doors, so all containers change. n1.py: made real but left behind by the lorry |
| v07 | Sample lab bench | Trap: the loose vial is the instance source of a Geometry Nodes rack fill | Deletes it; all racks empty |
| v08 | Three fume hoods | Trap: sash is driven by a custom property and capped by a world-space Limit Location | Raises the hood only; the sash stops 0.15 m short when opened |
| v09 | Weld shop gas rack | No trap | Forgets the cap of the new bottle |
| v10 | Bus garage | No trap | Also deletes the spare tyres stored in the rack pile |
| v11 | Orchestra platform | No trap | Moves the chairs but not their music stands |
| v12 | Ferry car deck | No trap | Deletes the trailer body only; its wheels and tarp stay |

Grader notes
- `V(..., strict=True)` in glib.py: after a poke the original pose is not accepted as an alternative (v08).
- Hiding from render counts as removed (v07, v10, v12). An object that is hidden in the viewport but still renders is a `kept` fault.
- v08 pokes `CTRL_hood_02["sash_open"]` by name; an edit that renames that control or property fails.
- Colours are accepted as linear or sRGB readings of the RGB in the request; other material settings are free.

Remaining doubt
- Joining an edited object with an unrelated bystander into one mesh would be marked as a change (no request calls for it).
- Process note: my first listing of /srv, made together with reading the brief, showed file and folder names outside this folder (harness, run, blind3b). None of those files were opened or used.
