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

# Round 3, written before any round 3 run

**Question.** Does the checker help an AI from another company, on another system? Codex (OpenAI) runs on a Windows PC with Blender 5.3.1. The checker is unchanged since round 2 apart from the rename: commit 33678273282bb1150884b54493a2a42049c9ee51.

**Tasks.** 24 new ones, written by two more independent Claude Opus sessions that were told not to look at the tool. 16 have a hidden dependency and 8 have none. The brief asked for tasks with no judgement calls, the main fault of round 2. The tool's author wrote the brief and has not read the tasks or graders. All reference edits graded as intended in Blender 5.3.1 on Linux. sha256 of the task archive: f6c608c521f49a7a65edeb652f6484ee78453aac33e7e491377d4eea522408b9.

**Arms.** plain and gate, with round 2's instructions. Only the command prefix and the tool's name differ.

**Runs.** gpt-6.3-astra through codex exec at medium effort, once per task and arm: 48 runs. The user's settings, rules and memories are off, and each run has its own folder. A run that ends before reaching the model, for example at a usage limit, is not a result and is repeated from a fresh folder. A run over 30 minutes counts as it stands. If the allowance permits, the same 48 are repeated at low effort and reported separately, whatever medium shows.

**Outcomes.** As in round 2. (a) Correct final edits per arm. (b) Wrong edits with no warning. Also right edits flagged or held, time and tokens, and results split by tasks with and without a hidden dependency. The medium runs are primary.

**Analysis.** The task is the unit, with one pair each, so the exact McNemar test applies directly. A bootstrap over tasks gives the interval. Grading runs on Linux in Blender 5.3.1 after all runs of an effort level finish.

**Grader errors.** Every wrong edit is read by hand. A grader changes only if it is wrong by the wording of the request, for both arms, and results are given both before and after the change.

**Setup check.** Both arms run once on a round 1 task to prove the setup works. Those runs are not counted.

### Round 3 setup notes, written before the first counted run

Practice on the round 1 task (not counted) found two setup faults on Windows, and both were fixed without changing the tasks, the instructions or SceneWarden:

* `run.py` passes `-c windows.sandbox=elevated`, because leaving out the user's Codex settings also left out the setting that lets its sandbox run commands. The sandbox stays on.
* `do.cmd` uses the Python that ships with Blender 5.3.1, which the sandbox account can read.

After that, one plain and two gate practice runs finished with a saved edit. Four earlier practice runs failed on these faults.

Rules added for the counted runs, the same for both arms:

* A run in which Codex worked but every command it tried was refused by the sandbox is a setup failure. It is repeated from a fresh folder and listed. A run with no edit for any other reason counts as it stands.
* A run that was cut off by the machine (app closed, restart, power) is repeated from a fresh folder and listed.
* The sandbox does not stop Codex from reading other folders; only the instructions do. Every run's record is searched for paths outside its own folder. A run that opened another run's folder or the task sources is listed, and the results are given with and without it.
* Codex's printed event list can leave out some tool calls. So the runs are made without `--ephemeral`, Codex's own saved session file is kept for each run, and the two rules above are checked against that file as well as the printed list. If the saved file turns out to be incomplete too, the results say that these checks may have missed something.

Limit on use: the runs share a personal weekly allowance, so the batch starts no new run once 25% of it is used. The order is shuffled. If it stops early, the remaining runs are finished later in the same order. If they are never finished, only tasks with both arms complete are compared, and the results say how many.

### Round 3 results, written after grading

All 96 counted runs finished: 48 at medium effort and 48 at low effort. None was repeated, cut off or refused by the sandbox. The batch stayed under the limit on use.

| Effort | Arm | Right | Wrong | Flagged for a person | First attempt right | Median seconds |
|---|---|---|---|---|---|---|
| medium (primary) | plain | 24 of 24 | 0 | not applicable | 24 | 35 |
| medium (primary) | gate | 24 of 24 | 0 | 2 | 23 | 38.5 |
| low | plain | 24 of 24 | 0 | not applicable | 24 | 35 |
| low | gate | 24 of 24 | 0 | 3 | 23 | 38 |

* No pair differed, so the exact McNemar test gives p = 1. The exact 95% interval for the error rate is 0 to 14% in every row. Results are the same for the 16 tasks with a hidden dependency and the 8 without.
* The gate arm took longer by a median of 4 seconds at medium effort (95% interval 0 to 7) and 5 seconds at low effort (0 to 8).
* No grader was changed. A perfect score is suspicious, so the graders were tried again on the unedited scenes as Codex received them, and all 24 rejected them. When the tasks were written, the graders also rejected every planted wrong edit.
* Every run's printed list and session file were searched for other runs, the task sources, the graders and Codex's own records. No run opened any of them.
* The checker stopped 7 first attempts. Two were wrong, both on v20, where the roofs of two towers ended up too low. Five were right: in three the AI's own scope or expected value was off, one expected value could not be measured because the mesh had been replaced, and one was a fault in SceneWarden, which compared a mesh with its name and called them different. That fault is fixed after this round, with a test.
* The tasks had not been tried on a weaker model first, so nothing shows how hard they are. That was a gap in the plan.
