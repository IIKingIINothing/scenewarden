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
