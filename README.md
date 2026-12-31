# SceneWarden

SceneWarden checks an AI's edit to a Blender scene before a person accepts it. The AI writes down what it may touch and what must be true afterwards. SceneWarden compares the whole scene before and after, reports anything else that changed, and writes a page a person reads before approving.

![The review page for one edit, with pictures before and after and the checks below](docs/review-page.png)

**AI did nearly all of this work under human supervision.** See [AUTHORSHIP.md](AUTHORSHIP.md).

## Does it help?

It depends on the AI. In three rounds, each on new tasks:

1. Version 0.1 did not help Claude Haiku and Sonnet.
2. Version 0.2 helped Claude Haiku and Sonnet.
3. Version 0.2 made no difference to the results of OpenAI's Codex, which got every edit right with and without it.

![Outcomes with and without the checker in all three rounds](docs/outcomes.png)

| Round 2, 36 edits each way | AI alone | AI with SceneWarden |
|---|---|---|
| Right edits | 26 | 33 |
| Wrong edits with no warning | 10 | 1 |
| Wrong edits flagged for a person | 0 | 2 |
| Right edits flagged for a person | 0 | 16 |

- **How it was tested.** Twelve tasks with hidden side effects, written and graded by a separate AI session that never saw the tool. Claude Haiku did each task twice each way, Claude Sonnet once. The plan was written before the first run.
- **How sure this is.** Pairing the edits by task and model, the exact McNemar test gives p = 0.04 for right edits and p = 0.01 for unwarned wrong edits. Repeats of one task are not independent. Counting whole tasks, five improved and none got worse, which gives p = 0.06. Treat this as promising and small.
- **Where the gain came from.** With SceneWarden 29 of 36 first attempts were already right. Repairs after a failed check fixed 4 more. The first attempts were graded after the results were known, so this part is exploratory.
- **What it costs.** Half the edits still ask a person to look, and 16 of those 18 were fine. Haiku's median run took 114 seconds, up from 69.
- **Round 3, Codex.** 24 new tasks, 16 of them with a hidden dependency, once each way at medium effort and again at low effort. All 96 final edits were right, so there was nothing for the checker to save. No errors in 24 edits still leaves room for a true error rate of up to 14% (95% interval). With SceneWarden, 5 of 48 right edits were flagged for a person and the median run took 38 seconds, up from 35. It caught one wrong first attempt at each effort level, on the same task, and Codex fixed both. Codex alone got that task right the first time.
- **What round 3 cannot say.** The tasks differ from round 2, and no Claude model has tried them. So the rounds do not compare Codex with Claude, and the round 3 tasks may simply be easier.
- **Round 1.** Version 0.1 blocked 9 of 21 right edits, so only 12 of 24 were delivered, against 19 of 24 for the AI alone. It also let 3 wrong edits through. Reading those failures led to version 0.2.

The tool was called SceneGate during these tests, so the records use that name. The [protocol](experiment/PROTOCOL.md) records every change of plan, including 18 voided runs and graders deleted by mistake and rewritten before use. Every script, scope and verdict from round 2 is in [experiment/runs_round2](experiment/runs_round2), and from round 3 in [experiment/runs_round3](experiment/runs_round3).

## What it catches

- Any setting of any part of the file that changed outside the scope, including shared meshes and materials.
- Parts that ended up somewhere else at any checked frame, including copies made by instances.
- Links that no longer work. SceneWarden nudges each part others depend on, before and after, and compares what follows.
- Promises that were not kept, with the measured value.

It also names hidden links before the edit, such as "Moving Hinged door also moves Door pull".

## Try it

You need Python 3.10 or later and Blender. It was built with Blender 5.2.6 on Linux, and the tests of version 0.2.0 also passed with Blender 5.3.1 on Linux and Windows. There is nothing else to install.

```
export SCENEWARDEN_BLENDER=/path/to/blender
python3 examples/demo.py /tmp/door
```

The demo narrows a cupboard door twice. The quick edit scales the door object, which also squeezes the handle, and fails. The careful edit passes. Open `/tmp/door/review.html` to see the page above.

The steps on your own scene:

```
python3 -m scenewarden begin scene.blend job --request "Make the door 5 cm narrower"
python3 -m scenewarden preview job scope.json
python3 -m scenewarden lock job scope.json
python3 -m scenewarden edit job edit.py
python3 -m scenewarden review job
python3 -m scenewarden approve job --by "Your name" --reason "Looks right" --output new.blend
```

An AI client can use the same steps through `python3 -m scenewarden mcp`. Approving is left out there, so an AI cannot approve through it. `examples/scope.json` shows a scope.

**PASS** means the edit stayed in its first scope. **REVIEW** means it passed after the AI widened that scope, with its reason on the page. **FAIL** means something is still wrong.

## Limits

- A wrong scope passes. In the one unwarned wrong edit, the AI had decided the floor studs should move with the ladder and wrote that down. A person has to read the scope.
- The benefit has been shown only for Claude Haiku and Sonnet, in one small round. An AI that rarely makes these mistakes gains nothing measurable here and still pays in time and flags.
- The same family of AI built the tool, wrote all the tasks and did the edits in rounds 1 and 2. The scenes are synthetic. Real production files are untested.
- Two tasks turn on a judgement call about what counts as damage. Without them the count is 24 of 30 right alone and 29 of 30 with SceneWarden.
- It checks structure, positions and settings. It does not judge whether the result looks good.
- Edit scripts run as normal Python in Blender. SceneWarden keeps the original safe from ordinary mistakes. It is not a sandbox for hostile code.
- The record shows if someone edits it by accident. Someone who rewrites the whole record can hide that.

## Related work

Several 2026 papers measure whether AI edits damage the rest of a 3D scene, mostly by scoring afterwards: [BlenderWorks](https://arxiv.org/abs/2612.43824), [EditHero](https://arxiv.org/abs/2610.02298) and [Code4Scene](https://arxiv.org/abs/2609.36777). [RevGuard](https://arxiv.org/abs/2611.40161) applies a similar contract idea to LaTeX documents. SceneWarden puts the check inside the edit, tests what still follows what, and measures the effect against the same AI without it. Claude read those papers through summaries of their pages, and there may be others.

## Tests

```
SCENEWARDEN_BLENDER=/path/to/blender python3 -m unittest discover -s tests -t .
```

License: GPL-3.0-or-later.
