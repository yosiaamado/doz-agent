"""fe-base's ui_lint.py: what the design rules catch, and what they must leave alone.

Run from the repo root: python -m unittest discover -s tests
"""
import importlib.util
import os
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "plugins", "skills", "design", "fe-base", "scripts", "ui_lint.py")
spec = importlib.util.spec_from_file_location("ui_lint", SCRIPT)
ui_lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui_lint)


def rules(text, ext=".css"):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "x" + ext)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return [rule for _, rule, _ in ui_lint.lint(path)]


class DesignRulesTest(unittest.TestCase):
    def check(self, rule, hits, clean):
        for ext, text in hits:
            with self.subTest(hit=text):
                self.assertIn(rule, rules(text, ext))
        for ext, text in clean:
            with self.subTest(clean=text):
                self.assertNotIn(rule, rules(text, ext))

    def test_off_scale_space(self):
        self.check("off-scale-space", [
            (".css", ".a { padding: 13px; }"),
            (".css", ".a { margin: 0 auto 17px }"),
            (".css", ".a { margin-inline-start: -23px; }"),
            (".css", ".a { gap: 8px 14px; }"),
            (".tsx", '<div className="flex gap-[13px]">'),
            (".tsx", '<div className="px-[18px]">'),
        ], [
            (".css", ".a { padding: 4px 8px; margin: 12px 16px 24px 32px; gap: 48px }"),
            (".css", ".a { padding: 6px 10px; margin-top: 1px; margin-left: -2px }"),
            (".css", ".a { padding: 0.8125rem; margin: var(--space-13px) }"),
            (".css", ".a { padding: calc(100% - 13px) }"),
            (".css", ".a { width: 13px; border: 5px solid; scroll-padding: 13px }"),
            (".tsx", '<div className="p-4 gap-[16px] w-[13px]">'),
        ])

    def test_gradient_text(self):
        self.check("gradient-text", [
            (".css", ".a { -webkit-background-clip: text; color: transparent }"),
            (".tsx", '<h1 className="bg-gradient-to-r bg-clip-text text-transparent">'),
            (".tsx", 'style={{ backgroundClip: "text" }}'),
            (".tsx", 'style={{ WebkitBackgroundClip: "text" }}'),
        ], [
            (".css", ".a { background: linear-gradient(red, blue); background-clip: padding-box }"),
        ])

    def test_fractional_font(self):
        self.check("fractional-font", [
            (".css", ".a { font-size: 12.5px }"),
            (".tsx", '<p className="text-[11.5px]">'),
        ], [
            (".css", ".a { font-size: 0.875rem; line-height: 1.5; letter-spacing: 0.5px }"),
            (".tsx", '<p className="text-[13px]">'),
        ])

    def test_emoji_icon(self):
        self.check("emoji-icon", [
            (".tsx", "<button>\U0001F4DE Call</button>"),
            (".tsx", "<span>\u26A0\uFE0F Late</span>"),
        ], [
            (".tsx", "<span>\u2713 On time \u2715 Absent \u2192 \u2026 \u26A0 \u2605</span>"),
            (".tsx", "// \U0001F4DE note to self"),
        ])

    def test_hidden_overridden(self):
        css = "<style>.bar { display: flex }</style>"
        self.check("hidden-overridden", [
            (".html", css + '<div class="bar" hidden>x</div>'),
            (".html", css + '<div class="bar" hidden>x</div><script>q(".bar:not([hidden]) b")</script>'),
        ], [
            (".html", css + '<div class="bar">x</div>'),
            (".html", css + "<style>[hidden] { display: none !important }</style>" + '<div class="bar" hidden>x</div>'),
            (".html", "<style>.bar { color: red }</style>" + '<div class="bar" hidden>x</div>'),
            (".html", css + '<input class="bar" type="hidden">'),
        ])

    def test_enter_cancels(self):
        self.check("enter-cancels", [
            (".html", '<form><input><button value="x">Cancel</button><button>Share</button></form>'),
            (".html", '<form><button formnovalidate aria-label="Close"><svg></svg></button><button>Share</button></form>'),
        ], [
            (".html", '<form><input><button type="button">Cancel</button><button>Share</button></form>'),
            (".html", '<form><input><button>Share</button><button>Cancel</button></form>'),
            (".html", '<button>Cancel</button>'),
        ])

    def test_reserved_global(self):
        self.check("reserved-global", [
            (".html", "<script>\nconst a = {};\nconst top = 1;\n</script>"),
            (".html", "<script>let location = 'x'</script>"),
        ], [
            (".html", "<script>\nfunction f() {\n  const top = 1;\n}\n</script>"),
            (".html", '<script type="module">const top = 1;</script>'),
            (".html", "<script>const topItem = 1; el.style.top = 0;</script>"),
            (".ts", "const top = 1;"),
        ])


if __name__ == "__main__":
    unittest.main()
