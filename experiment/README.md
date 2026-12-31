# The experiment

The tool was called SceneGate when these runs were made. The records keep that name.

- `PROTOCOL.md`: the plan, every change to it, and notes after grading.
- `round1.json`, `round2.json`: one row per run.
- `runs_round2/`: every scope, script, amendment and verdict, named task, model, arm, repeat.
- `tasks_round1/`, `tasks_round2/`: requests, graders and reference edits. Round 2 also has the scripts that build its scenes. They contain the answers, so keep them from any AI you test.
- `harness/`: the scripts that set up, ran and graded the runs. Their paths are the ones used on the test machine.
- `analysis.py`: the statistics and the figure, exported from Claude Science. The agent runs and the Blender grading ran outside it.

**Which model ran.** The model names for rounds 1 and 2 are the ones requested when each run was started. The runs were made as sub-agents and their transcripts were not saved, so the files here cannot confirm the model that served each reply, or rule out Claude Code's optional advisor feature, which lets a second model give advice. The advisor is off unless someone turns it on, and no setting for it was found when this was checked after the runs. Both arms were started the same way. Round 3 keeps each run's full event record.
