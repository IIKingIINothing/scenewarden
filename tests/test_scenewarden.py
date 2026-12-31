"""Damage a scene in known ways and see that each is caught, and that correct edits pass.

Set SCENEWARDEN_BLENDER, or have blender on the path, to run the end to end tests.
"""
from concurrent.futures import ThreadPoolExecutor
import copy
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from scenewarden import blender, compare, mcp, scope
from scenewarden.job import Job, JobError, _hash

try:
    BLENDER = blender.find()
except blender.BlenderError:
    BLENDER = None


def make(change=(), add=(), remove=(), expect=()):
    return {"schema": scope.SCHEMA, "change": [{"name": n, "aspects": a, **(e[0] if e else {})} for n, a, *e in change],
            "add": list(add), "remove": list(remove), "expect": list(expect)}


OBJ = "o = bpy.data.objects; m = bpy.data.materials\n"
BSDF = '.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0, 0, 1, 1)\n'
TALLER = make([("Door", ["geometry"])], expect=[{"type": "size", "object": "Door", "axis": "Z", "value": 2.2}])
TALL = OBJ + 'for v in o["Door"].data.vertices: v.co.z *= 1.1\n'
SHIFT = make([("Door", ["transform"])], expect=[{"type": "moved", "object": "Door", "by": [0.2, 0, 0]}])
BLUE = make([("Chair A", ["material"])], expect=[{"type": "color", "object": "Chair A", "value": [0, 0, 1]}])

# name, scope, edit, the kind of violation it must raise (None means it must pass), who is named
CASES = [
    ("taller door", TALLER, TALL, None, None),
    ("nothing done", TALLER, OBJ, "unmet", "Door"),
    ("moved door carries handle and lamp", SHIFT, OBJ + 'o["Door"].location.x += .2', None, None),
    ("bystander nudged", TALLER, TALL + 'o["Chair B"].location.y += .002', "outside", "Chair B"),
    ("handle unparented in place", TALLER, TALL + 'h = o["Handle"]; w = h.matrix_world.copy(); h.parent = None; h.matrix_world = w', "relation", "Handle"),
    ("constraint muted", TALLER, TALL + 'o["Lamp"].constraints[0].enabled = False', "outside", "Lamp"),
    ("constraint weakened", TALLER, TALL + 'o["Lamp"].constraints[0].influence = .9', "relation", "Lamp"),
    ("shared material painted", BLUE, OBJ + 'm["Red"]' + BSDF, "shared", "material:Red"),
    ("own material painted", BLUE, OBJ + 'a = o["Chair A"]; a.data = a.data.copy(); a.data.materials[0] = a.data.materials[0].copy(); a.data.materials[0]' + BSDF, None, None),
    ("shared mesh stretched", make([("Chair A", ["geometry"])], expect=[{"type": "size", "object": "Chair A", "axis": "Z", "value": 1}]),
     OBJ + 'for v in o["Chair A"].data.vertices: v.co.z *= 2', "shared", "mesh:Chair A"),
    ("driver replaced by its value", TALLER, TALL + 'o["Flap"].driver_remove("location", 2)', "relation", "Flap"),
    ("driver formula changed", TALLER, TALL + 'o["Flap"].animation_data.drivers[0].driver.expression = "0.5 + x * 0.2"', "relation", "Flap"),
    ("animation shortened", TALLER, TALL + 'k = o["Fan"].animation_data.action.layers[0].strips[0].channelbags[0].fcurves[0].keyframe_points[1]; k.co.x = 30', "outside", "action:FanAction"),
    ("door deleted and rebuilt", make([("Door", ["any"])], expect=[{"type": "size", "object": "Door", "axis": "Z", "value": 2.2}]),
     OBJ + 'd = o["Door"]; me = d.data; at = d.location.copy(); bpy.data.objects.remove(d); n = o.new("Door", me); bpy.context.scene.collection.objects.link(n); n.location = at\nfor v in me.vertices: v.co.z *= 1.1', "relation", "Handle"),
    ("cutter moved", make([("Hole", ["transform"])], expect=[{"type": "moved", "object": "Hole", "by": [-.5, 0, 0]}]),
     OBJ + 'o["Hole"].location.x -= .5', None, None),
    ("instance source changed", TALLER, TALL + 'bpy.data.meshes["Post"].vertices[3].co.z = 2', "outside", "mesh:Post"),
    ("copies in other places changed", make([("Post", ["geometry"])], expect=[{"type": "setting", "block": "Post", "path": "scale", "value": [1, 1, 2]}]),
     OBJ + 'o["Post"].scale.z = 2', "shared", "Post copy 1"),
    ("one copy moved", make([("Post copy 1", ["transform"])], expect=[{"type": "position", "object": "Post copy 1", "axis": "X", "value": .5}]),
     OBJ + 'o["Post copy 1"].location.x = .5', None, None),
    ("mesh swapped, expected by its name", make([("Chair B", ["geometry", "material"])], expect=[{"type": "setting", "block": "Chair B", "path": "data", "value": "Post"}]),
     OBJ + 'o["Chair B"].data = bpy.data.meshes["Post"]', None, None),
    ("wrong mesh swapped in", make([("Chair B", ["geometry", "material"])], expect=[{"type": "setting", "block": "Chair B", "path": "data", "value": "Floor"}]),
     OBJ + 'o["Chair B"].data = bpy.data.meshes["Post"]', "unmet", "Chair B"),
    ("hidden object", TALLER, TALL + 'o["Chair B"].hide_render = True', "outside", "Chair B"),
    ("stray object", TALLER, TALL + 'bpy.context.scene.collection.objects.link(o.new("Helper", None))', "added", "Helper"),
    ("allowed object", make(add=[{"name": "Vase*"}], expect=[{"type": "exists", "object": "Vase"}]),
     OBJ + 'bpy.context.scene.collection.objects.link(o.new("Vase", bpy.data.meshes["Post"]))', None, None),
    ("bystander deleted", TALLER, TALL + 'o.remove(o["Floor"])', "removed", "Floor"),
    ("render settings changed", TALLER, TALL + 'bpy.context.scene.render.resolution_x = 640', "outside", "scene:Scene"),
    ("units changed", TALLER, TALL + 'bpy.context.scene.unit_settings.scale_length = .5', "outside", "scene:Scene"),
    ("copy that follows nothing", make(add=[{"name": "Handle*"}], expect=[{"type": "count", "object": "Handle*", "value": 2}]),
     OBJ + 'n = o.new("Handle.001", o["Handle"].data); bpy.context.scene.collection.objects.link(n); n.location = (.35, .05, 1)', "later", "Handle.001"),
    ("playhead moved", TALLER, TALL + 'bpy.context.scene.frame_set(20)', None, None),
    ("override lost on the next frame", make([("Fan", ["transform"])], expect=[{"type": "setting", "block": "Fan", "path": "rotation_mode", "value": "XZY"},
        {"type": "size", "object": "Fan", "axis": "X", "value": .1, "tolerance": .02}]),
     OBJ + 'o["Fan"].rotation_mode = "XZY"; o["Fan"].rotation_euler.z = 1.5708', "unmet", "Fan"),
]


@unittest.skipUnless(BLENDER, "Blender was not found")
class Damage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        cls.scene = cls.dir / "scene.blend"
        subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python",
                        str(Path(__file__).with_name("scene.py")), "--", str(cls.scene)],
                       check=True, capture_output=True)

        def one(i):
            name, rules, code, _, _ = CASES[i]
            job = Job.begin(cls.scene, name, cls.dir / f"job{i}", BLENDER)
            job.lock(copy.deepcopy(rules))
            row = job.edit(code)
            return row["output"] if not row["ok"] else job.check()
        with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
            cls.results = list(pool.map(one, range(len(CASES))))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_known_edits(self):
        for (name, _, _, kind, who), result in zip(CASES, self.results):
            with self.subTest(name):
                self.assertIsInstance(result, dict, result)
                bad = [f for f in result["findings"] if f["violation"]]
                if kind is None:
                    self.assertEqual([f["text"] for f in bad], [])
                else:
                    self.assertIn((kind, scope.full(who)), [(f["kind"], f["name"]) for f in result["findings"]])

    def test_warnings_do_not_block(self):
        result = self.results[[c[0] for c in CASES].index("copy that follows nothing")]
        self.assertEqual(result["verdict"], "PASS")

    def test_original_is_untouched_and_record_holds(self):
        job = Job(self.dir / "job0", BLENDER)
        self.assertEqual(job.verify(), [])
        with self.assertRaises(JobError):
            job.lock(copy.deepcopy(TALLER))
        with self.assertRaises(JobError):
            job.decide(True, "", "looks right")
        row = job.decide(True, "Tester", "The door is taller", self.dir / "approved.blend")
        self.assertFalse(row["overrode_checker"])
        self.assertTrue((self.dir / "approved.blend").exists())
        self.assertEqual(self.scene.read_bytes(), (self.dir / "job0/original.blend").read_bytes())
        with self.assertRaises(JobError):
            job.edit(TALL)
        ledger = self.dir / "job0/ledger.jsonl"
        ledger.write_text(ledger.read_text().replace('"overrode_checker": false', '"overrode_checker": true'))
        text = ledger.read_text().splitlines()
        self.assertNotEqual(json.loads(text[1])["previous"], None)
        ledger.write_text("\n".join([text[0].replace("taller", "shorter"), *text[1:]]) + "\n")
        self.assertTrue(Job(self.dir / "job0", BLENDER).verify())

    def test_script_cannot_save_or_break_the_job(self):
        job = Job.begin(self.scene, "x", self.dir / "rogue", BLENDER, max_attempts=2)
        with self.assertRaises(JobError):
            job.edit(TALL)  # no scope yet
        job.lock(copy.deepcopy(TALLER))
        self.assertFalse(job.edit("raise ValueError('no')")["ok"])
        self.assertEqual(job.current().name, "original.blend")
        self.assertTrue(job.edit(TALL)["ok"])
        with self.assertRaises(JobError):
            job.edit(TALL)  # attempts used up

    def test_vacuous_expectation_is_refused(self):
        job = Job.begin(self.scene, "x", self.dir / "vacuous", BLENDER)
        with self.assertRaisesRegex(JobError, "already true"):
            job.lock(make([("Door", ["geometry"])], expect=[{"type": "exists", "object": "Door"}]))

    def test_preview_names_hidden_links(self):
        job = Job.begin(self.scene, "x", self.dir / "preview", BLENDER)
        told, measured = job.preview(make([("Door", ["transform"]), ("Rig", ["settings"]), ("Chair A", ["geometry"]),
                                           ("Hole", ["transform"]), ("Fan", ["transform"]), ("Post", ["geometry"])],
                                          expect=[{"type": "size", "object": "Door", "axis": "Z", "value": 2.2}]))
        text = "\n".join(told)
        for piece in ("Lamp has a constraint", "Flap has a driver that reads Rig", "mesh Chair A is also used by Chair B",
                      "Wall has a modifier", "Fan has animated or driven rotation_euler", "Post copy 1, Post copy 2 show copies"):
            self.assertIn(piece, text)
        self.assertEqual([ok for ok, _ in measured], [False])
        self.assertIn("2.0000 m", measured[0][1])
        self.assertIsNone(job.scope)

    def test_amendment_is_recorded_and_needs_review(self):
        job = Job.begin(self.scene, "x", self.dir / "amend", BLENDER)
        job.lock(copy.deepcopy(TALLER))
        job.edit(TALL + 'o["Floor"].location.z = -.06')
        self.assertEqual(job.check()["verdict"], "FAIL")
        with self.assertRaises(JobError):
            job.amend({"change": [{"name": "Floor", "aspects": ["transform"]}]}, " ")
        job.amend({"change": [{"name": "Floor", "aspects": ["transform"]}]}, "The floor must drop to fit the door")
        self.assertEqual(job.check()["verdict"], "REVIEW")
        self.assertEqual(job.verify(), [])

    def test_mcp_conversation(self):
        folder = str(self.dir / "mcp")
        calls = [("begin", {"scene": str(self.scene), "folder": folder, "request": "Make the door 2.2 m tall"}),
                 ("list", {"folder": folder, "pattern": "Door"}), ("lock", {"folder": folder, "scope": TALLER}),
                 ("edit", {"folder": folder, "code": TALL}), ("approve", {"folder": folder}), ("list", {})]
        lines = [{"id": 0, "method": "initialize"}, {"method": "notifications/initialized"}, {"id": 1, "method": "tools/list"}]
        lines += [{"id": i + 2, "method": "tools/call", "params": {"name": n, "arguments": a}} for i, (n, a) in enumerate(calls)]
        out = io.StringIO()
        mcp.serve(BLENDER, io.StringIO("\n".join(json.dumps({"jsonrpc": "2.0", **x}) for x in lines)), out)
        got = [json.loads(x) for x in out.getvalue().splitlines()]
        self.assertEqual([g["id"] for g in got], list(range(8)))
        self.assertNotIn("approve", [t["name"] for t in got[1]["result"]["tools"]])
        self.assertIn("moves 2", got[3]["result"]["content"][0]["text"])
        self.assertIn("PASS", got[5]["result"]["content"][0]["text"])
        self.assertTrue(got[6]["result"]["isError"] and got[7]["result"]["isError"])


class Scope(unittest.TestCase):
    before = {"stored": {"object:Door": {}, "object:Bolt [1]": {}, "material:Oak": {}}}

    def test_every_problem_is_listed(self):
        with self.assertRaises(scope.ScopeError) as caught:
            scope.validate(make([("Dor", ["geometry"]), ("*", ["any"]), ("Door", ["colour"])],
                                expect=[{"type": "size", "object": "Door"}, {"type": "pretty"}]), self.before)
        self.assertEqual(len(str(caught.exception).splitlines()), 5)

    def test_brackets_in_names(self):
        self.assertTrue(scope.matches("object:Bolt [1]", "Bolt [1]"))
        self.assertTrue(scope.matches("object:Bolt [1]", "Bolt [*"))
        self.assertFalse(scope.matches("object:Bolt 1", "Bolt [1]"))

    def test_rounding_is_not_a_change(self):
        self.assertTrue(compare.close([0.1, 1], [0.10000001, 1]))
        self.assertFalse(compare.close([0.1], [0.1001]))

    def test_wildcard_expectation_covers_every_match(self):
        def scene(second):
            return {"frame": 1, "stored": {"object:Door 1": {}, "object:Door 2": {}}, "posed": {"1": {
                "object:Door 1": {"box": [[0, 0, 0], [1, 1, 1]]}, "object:Door 2": {"box": [[0, 0, 0], [second, 1, 1]]}}}}
        want = {"type": "size", "object": "Door *", "axis": "X", "value": 1}
        self.assertTrue(compare.expectation(want, scene(1), scene(1))[0])
        met, text = compare.expectation(want, scene(1), scene(2))
        self.assertFalse(met)
        self.assertIn("1 of 2", text)
        self.assertFalse(compare.expectation({**want, "object": "Drawer *"}, scene(1), scene(1))[0])

    def test_hash_covers_order(self):
        self.assertNotEqual(_hash({"a": [1, 2]}), _hash({"a": [2, 1]}))


if __name__ == "__main__":
    unittest.main()
