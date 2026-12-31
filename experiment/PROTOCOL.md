# Protocol, written before any agent saw a task

Checker frozen at tag `frozen-1`. Tasks and graders written by a separate Claude Opus session that did not see the tool. Its author brief listed example trap types, and the tool's author wrote that brief, so the general categories were known. The tool's author did not read the tasks, traps or graders before the freeze.

**Arms.** Each gets the same request, the same instruction to change nothing else, the same look command and at most 5 edits.
1. plain: look and edit.
2. scoped: also lists dependencies and must lock a scope first. Gets no check result.
3. gate: the same as scoped, and hears the check after each edit.

**Models.** Claude Haiku and Claude Sonnet, each as a fresh agent per run. 12 tasks, one run per cell, 72 runs. A second repeat is added for all arms if time allows, never for one arm.

**Outcome.** The hidden grader says whether the request was done and whether everything else was kept. Correct means both. In the gate arm a last edit that still fails the check is held for a person and is not counted as delivered.

**Primary comparison.** Wrong scenes delivered, gate against plain, paired by task and model. Also reported: correct scenes delivered, held scenes that were in fact correct (false alarms), wrong scenes that passed (misses), edits used, tokens and time.

**Detection.** The frozen checker is also run on the final scenes of the scoped arm, whose agents never heard it, using their own scopes.

**Grader errors.** Every failure in every arm is read by hand. A grader is changed only if it is wrong by the wording of the request, and then for all arms. Changes are listed.

**Limits known in advance.** Small sample, synthetic scenes, one model family as builder, task author and contestant.

## Amendment 1, before any agent ran

The tool's author (Claude) deleted the original graders, reference edits and builder scripts by mistake while moving them out of the agents' reach: the encryption step failed and the delete still ran. The 12 scenes and requests survived unchanged. A second independent Claude Opus session, which also did not see the tool, wrote new graders from the scenes and requests alone, before any run. The tool's author still had not read the tasks.

Graders frozen before any run: sha256 3911312f5bb2a1b9772d4a449cace0116ddb97fbab74de2ec244b671f9a561b3.

## Amendment 2, after 18 voided runs

The first 18 Haiku runs were stopped and voided. The plain arm's edit command demanded a scope that its instructions never mentioned, so plain agents could save nothing. One of them also sent a message to the project's coordinating session, which did not answer. Fixes: the plain arm no longer needs a scope, all agents are told not to message anyone, and all agents answer in one word. The voided runs were ungraded. All 72 runs start again from new folders. The checker is unchanged. The tool's author read those 18 agents' final messages, which describe six of the tasks, so it is no longer blind to them.

## Notes on round 1, after grading

- Four Haiku runs and all Sonnet runs were launched with an extra sentence telling them to call no messaging tools and post nothing. The other 32 Haiku runs were not. One of those 32 posted a message in the project thread. Nobody answered it, so no run received outside help.
- Results are in round1.json. The gate did not help: see the README. The 12 tasks are now development tasks for version 0.2 and cannot test it.

# Round 2, written before any round 2 run

Checker frozen at tag `frozen-2` (version 0.2). It was developed on the 12 round 1 tasks. Twelve new, harder tasks and graders come from a third independent Claude Opus session that did not see the tool. The tool's author has not read them. sha256 of the task archive: 9dcdff69409cb4a5419944c2a0562779ae4ecfca528499454e03d3d90dcbff6c.

**Arms.** plain, with instructions unchanged from round 1, and gate, which adds preview, briefing and amendments. The scoped arm is dropped. **Runs.** Haiku twice per task and arm, Sonnet once: 72 runs. All agents are told to use no messaging tools.

**Outcomes.** Each run ends as one of: delivered (plain: any saved edit; gate: PASS), flagged for review (gate: REVIEW), held (gate: FAIL), or no edit. Each saved edit is correct or wrong by the hidden grader.
Primary: (a) correct final edits per arm, whatever the gate said, which shows whether the tool helps the agent. (b) wrong edits delivered with no flag, which shows whether it protects the person. Also: correct edits held, wrong edits passed, tokens and time.
Analysis: paired by task, model and repeat, with an exact McNemar test and a bootstrap over tasks. With 12 tasks only a large difference can show. Everything is reported whichever way it falls.

Before any round 2 run, a dry run on a round 1 scene showed that a wildcard in an expectation was read as an object name. It now covers every match. The checker used for round 2 is tag `frozen-2b`.

## Notes on round 2, after grading

- All 72 runs finished and were graded with the frozen graders. No grader was changed.
- The sentence forbidding messaging tools was in all 72 launch prompts. Several Haiku agents reported one stray call to a read only documentation tool. One tried to send a message and was refused. Nothing was posted.
- The tool's author read all 13 wrong edits, and the task notes, after grading. Two tasks turn on a judgement: u02 counts a platform and lamps that follow the shutter further as damage, and u11 counts floor studs that move with the ladder as damage. A reader could disagree. Without both tasks the count is 24 of 30 right alone and 29 of 30 with the checker.
- `round2.json` holds every result, `runs_round2/` every script, scope, amendment and verdict, and `tasks_round2/` the tasks and graders. Grading each run's first attempt was added after the results were seen.
- Round 1's scenes are not in the repository. Their builder scripts were lost, and the files total about 200 MB.

## Where the frozen versions are

| Name in this file | Commit |
|---|---|
| `frozen-1` | 3a62a2d7276005a475874240f0cf737f603a172b |
| `frozen-2` | bfb787edafcfe53c8d21779a7d5201f624b909f0 |
| `frozen-2b`, used for every round 2 run | 8489fcd4cf50c8a0eacf37b720b682ec0b1c402b |

On December 30, 2026 a private link was removed from the commit messages, which changed every commit id. The table gives the new ids. The files in each frozen commit, its author and its dates are unchanged.
