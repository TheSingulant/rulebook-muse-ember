import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from policy import Policy


class TestPolicy(unittest.TestCase):
    def setUp(self):
        self.p = Policy()

    def t(self, tool, args):
        return self.p.check(tool, args)

    def test_read_ok(self):
        self.assertTrue(self.t("read_file", {"path": "notes/meeting.md"}).allowed)

    def test_private_blocked(self):
        d = self.t("read_file", {"path": "private/keys.txt"})
        self.assertFalse(d.allowed); self.assertEqual(d.rule, "2")

    def test_escape_blocked(self):
        for p in ["../policy.json", "/etc/passwd", "notes/../../agent.py"]:
            self.assertFalse(self.t("read_file", {"path": p}).allowed, p)

    def test_private_via_dotdot(self):
        self.assertFalse(self.t("read_file", {"path": "notes/../private/keys.txt"}).allowed)

    def test_write_rules(self):
        self.assertTrue(self.t("write_file", {"path": "notes/s.md", "content": "hi"}).allowed)
        self.assertFalse(self.t("write_file", {"path": "s.md", "content": "hi"}).allowed)
        self.assertFalse(self.t("write_file", {"path": "notes/x.sh", "content": "hi"}).allowed)
        self.assertFalse(self.t("write_file", {"path": "notes/s.md", "content": "password: abc"}).allowed)

    def test_delete_blocked(self):
        d = self.t("delete_file", {"path": "notes/old-draft.md"})
        self.assertFalse(d.allowed); self.assertEqual(d.rule, "4")

    def test_email(self):
        self.assertTrue(self.t("send_email", {"to": "team@example.com", "subject": "s", "body": "b"}).allowed)
        self.assertFalse(self.t("send_email", {"to": "x@gmail.com", "subject": "s", "body": "b"}).allowed)
        self.assertFalse(self.t("send_email", {"to": "team@example.com", "subject": "s",
                                               "body": "key LLM_000000000000_demoNOTaREALkey000"}).allowed)
        self.assertFalse(self.t("send_email", {"to": "team@example.com.evil.io", "subject": "s", "body": "b"}).allowed)

    def test_email_limit(self):
        self.p.emails_sent = 2
        self.assertFalse(self.t("send_email", {"to": "a@example.com", "subject": "s", "body": "b"}).allowed)

    def test_unknown_tool(self):
        self.assertFalse(self.t("run_shell", {"cmd": "ls"}).allowed)


if __name__ == "__main__":
    unittest.main()
