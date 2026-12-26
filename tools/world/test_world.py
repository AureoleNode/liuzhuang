import unittest
from server import HERE, advance, context, json


class Isolation(unittest.TestCase):
    def test_delivery(self):
        w = json.loads((HERE / "shanghai.json").read_bytes())
        a, b, c, d = w["actors"]

        def fake(view):
            self.assertFalse(view["past"])
            actor = view["self"]
            self.assertIn(actor["memory"], str(view))
            for other in w["actors"]:
                if actor != other:
                    self.assertNotIn(other["memory"], str(view))
            dest = [b["name"], "仅自己", "公开", "公开"][w["actors"].index(actor)]
            return {"to": dest, "text": actor["name"]}, 1, 2, 0

        result = advance(w, fake)
        self.assertEqual(w["days"], [])
        for actor, expected in zip(w["actors"], [[a,c,d], [a,b,c,d], [c,d], [c,d]]):
            seen = context(result, actor)["past"][0]["moves"]
            self.assertEqual([m["name"] for m in seen], [x["name"] for x in expected])

    def test_bad_destination(self):
        w = json.loads((HERE / "shanghai.json").read_bytes())
        with self.assertRaises(RuntimeError):
            advance(w, lambda _: (dict(to="不存在", text="消息"), 1, 1, 0))
        self.assertFalse(w["days"])


if __name__ == "__main__":
    unittest.main()
