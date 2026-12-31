# Tasks v13 to v24

| Task | Scene | Trap | What naive.py gets wrong |
|---|---|---|---|
| v13 | Physiotherapy room | none | deletes only the wheelchair's root empty, so its parts stay |
| v14 | Football pitch, move one goal | net is shaped by hook modifiers on unparented empties, one of them animated | moves posts and net but not the hooks, so the net is pulled out of shape |
| v15 | Walled garden borders | geometry nodes pick plants by their place in a collection; potted lavender shares the mesh | deletes the library plant, so the numbering shifts and other plants change kind |
| v16 | Lake jetty, two more bays | none | forgets the ropes of the new bays |
| v17 | Hospital bed, second handset | rail is bone-parented, the bones are driven by custom properties | new handset has no parent, so it stays behind when the bed control is moved |
| v18 | Fountain, one jet twice as tall | all jets share one NLA action; the spray height is a driver on the jet's own scale | doubles the keys of the shared action, so all jets grow |
| v19 | Chapel, move the round window | two walls, each cut by its own hidden boolean cutter | moves the window parts only, the holes stay |
| v20 | Toy castle | none | raises the roof but leaves pole and flag behind |
| v21 | Pool with inflatable duck, longer beak | animated shape keys | changes only the basis, so the beak shrinks back when a key is on |
| v22 | Sports arena, move a seat row | array modifiers with object offsets on unparented empties | moves only the row object, so the seat spacing skews |
| v23 | Pergola 40 cm taller | none | leaves the lantern cords behind |
| v24 | Unwrapping a present | closed and opened versions are swapped by visibility keys; red ribbon material shared | recolours only the closed version, so the ribbon is red again from frame 60 |

`glib.py` was extended: added objects (`new`), and joined or split edited parts are compared as one lump (totals plus sampled surface and colour).

Remaining doubt
- v23: posts lengthened with a spliced piece pass if the piece butts on top; one that overlaps deeply inside the old post may fail.
- v13, v24: a colour made with a node other than Principled Base Color or an RGB node linked to it is not recognised.
- v13, v24: colours are accepted when typed either as linear values or as sRGB.
