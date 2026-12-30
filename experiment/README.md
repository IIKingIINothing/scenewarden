# The experiment

The tool was called SceneGate when these runs were made. The records keep that name.

- `PROTOCOL.md`: the plan, every change to it, and notes after grading.
- `round1.json`, `round2.json`: one row per run.
- `runs_round2/`: every scope, script, amendment and verdict, named task, model, arm, repeat.
- `tasks_round1/`, `tasks_round2/`: requests, graders and reference edits. Round 2 also has the scripts that build its scenes. They contain the answers, so keep them from any AI you test.
- `harness/`: the scripts that set up, ran and graded the runs. Their paths are the ones used on the test machine.
- `analysis.py`: the statistics and the figure, exported from Claude Science. The agent runs and the Blender grading ran outside it.
