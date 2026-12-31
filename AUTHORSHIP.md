# Who did what

AI did nearly all of the work here, under human supervision.

| Part | Made by |
|---|---|
| Goals, direction and the decision to release | Christian Lunsford |
| Design, code, tests, experiment, analysis and text | Claude (Anthropic) |
| The hidden tasks and graders | Five separate Claude Opus sessions that did not see the tool |
| The edits in the experiment | Claude Haiku and Claude Sonnet in rounds 1 and 2, OpenAI Codex (gpt-6.3-astra) in round 3 |
| The sideboard scene in `examples/` | Claude, for the earlier project [SceneContract](https://github.com/IIKingIINothing/scenecontract) |

SceneWarden follows from SceneContract, which checks a scene against a written contract. The code here was written new.

The same family of AI built the tool, wrote its tests and, in rounds 1 and 2, took them. The README lists that as a limit.
