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
