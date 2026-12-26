import unittest
from server import HERE, advance, context, json


class Isolation(unittest.TestCase):
    def test_disclosure_is_optional_and_delayed(self):
        w = json.loads((HERE / "shanghai.json").read_bytes())
        govt, platform, driver, rider = [a["name"] for a in w["actors"]]
        w.update(event="内部决定取消奖励", audience=[platform])

        def wait(view):
            self.assertEqual(view["now"], w["event"] if view["self"]["name"] == platform else "")
            return dict(to="仅自己", text="等待"), 1, 1, 0

        one = advance(w, wait)
        self.assertEqual(one["audience"], [])

        def notify(view):
            if view["self"]["name"] == platform:
                self.assertEqual(view["past"][0]["event"], w["event"])
                return dict(to=driver, text="下周停奖"), 1, 1, 0
            self.assertNotIn("取消奖励", str(view))
            self.assertNotIn("下周停奖", str(view))
            return dict(to="仅自己", text="等待"), 1, 1, 0

        two = advance(one, notify)
        for actor in w["actors"]:
            view = str(context(two, actor))
            self.assertEqual("取消奖励" in view, actor["name"] == platform)
            self.assertEqual("下周停奖" in view, actor["name"] not in [govt, rider])

    def test_scope_and_legacy(self):
        w = json.loads((HERE / "shanghai.json").read_bytes())
        w["event"] = "指定事件"
        for invalid in [[], ["未知"], None]:
            with self.assertRaises(ValueError):
                advance(dict(w, audience=invalid), self.fail)
        w["days"] = [dict(event="旧公开事件", moves=[])]
        w["audience"] = [a["name"] for a in w["actors"][:2]]
        for i, actor in enumerate(w["actors"]):
            view = context(w, actor)
            self.assertEqual(view["past"][0]["event"], "旧公开事件")
            self.assertEqual(view["now"], w["event"] if i < 2 else "")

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
