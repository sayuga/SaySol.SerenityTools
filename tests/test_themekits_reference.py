"""Regression checks for private ThemeKits candidates, without host claims."""
import json
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
CAPSULE = ROOT / "src/Tools/ThemeKits"
TS = CAPSULE / "ts"


def luminance(value):
    def linear(byte):
        c = byte / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    rgb = bytes.fromhex(value.removeprefix("#"))
    return sum(linear(channel) * weight
               for channel, weight in zip(rgb, (0.2126, 0.7152, 0.0722), strict=True))


def contrast(first, second):
    dark, light = sorted(map(luminance, (first, second)))
    return (light + 0.05) / (dark + 0.05)


class ThemeKitsReference(unittest.TestCase):
    def test_staging_is_private_and_separate_from_control(self):
        pkg = json.loads((TS / "package.json").read_text())
        lock = json.loads((TS / "package-lock.json").read_text())
        control = yaml.safe_load((CAPSULE / "capsule.yaml").read_text())
        self.assertIs(pkg["private"], True)
        self.assertNotEqual(pkg["version"], control["capsule"]["version"])
        self.assertEqual(pkg["version"], lock["packages"][""]["version"])
        self.assertEqual(pkg["version"], lock["version"])
        self.assertFalse(pkg.get("dependencies"))
        self.assertEqual(control["installation"]["files"], [])
        self.assertTrue(control["installation"]["human_gates"])

    def test_sidebar_foreground_and_focus_pairs(self):
        css = (TS / "src/themes.css").read_text()
        # Plain token blocks only. Browser tests also cover the cascade.
        blocks = re.findall(r'^:root\[data-saysol-theme="(\w+)"\] \{([^}]+)\}', css, re.M)
        colors = {}
        for name, block in blocks:
            colors.setdefault(name, {}).update(re.findall(r"--([\w-]+): (#[\da-fA-F]{6});", block))
        self.assertEqual(set(colors), {"light", "dark", "logistics", "future"})
        for name, tokens in colors.items():
            active = tokens.get("s-sidebar-link-active-bg", tokens["saysol-surface-alt"])
            for background in (tokens["saysol-surface"], active):
                with self.subTest(theme=name, background=background):
                    self.assertGreaterEqual(contrast(tokens["saysol-text"], background), 4.5)
                    self.assertGreaterEqual(contrast(tokens["saysol-primary"], background), 3)
