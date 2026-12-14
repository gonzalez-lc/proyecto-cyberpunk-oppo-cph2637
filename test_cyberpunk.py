"""Pruebas CLI sin teléfono. Ejecutar: python -m unittest -v."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("cyberpunk.py").resolve()
PACKAGE = "com.dla.android"
FAKE = """#!/usr/bin/env python3
from pathlib import Path
import os
import sys
a = sys.argv[1:]
f = Path("fake-state")
state = int(f.read_text()) if f.exists() else 0
p = "com.dla.android"
if a == ["devices"]:
    print("List of devices attached")
    print(os.environ.get("FAKE_SERIAL", "TEST") + "\\tdevice")
    if os.environ.get("FAKE_MULTI"):
        print("MORE\\tdevice")
    sys.exit()
assert a[0] == "-s"
a = a[2:]
if a[:2] == ["shell", "getprop"]:
    print({"ro.product.model": os.environ.get("FAKE_MODEL", "CPH2637"),
           "ro.build.version.incremental": "16.0.5.1301(EX01)",
           "ro.build.display.id": "F.83"}[a[2]])
elif a[:4] == ["shell", "pm", "list", "packages"]:
    if "-d" not in a or state == 3:
        print("package:" + p)
elif a[:3] == ["shell", "dumpsys", "package"]:
    print(f"  User 0: installed=true enabled={state} instant=false")
elif a[:2] == ["shell", "pm"]:
    assert a[3:] == ["--user", "0", p], a
    method = a[2]
    if os.environ.get("FAKE_REFUSE"):
        print("Failure [TEST]")
        sys.exit(1)
    f.write_text(str({"default-state": 0, "enable": 1, "disable-user": 3}[method]))
elif a[:2] == ["shell", "am"]:
    assert a in [
        ["shell", "am", "force-stop", "com.oplus.camera"],
        ["shell", "am", "start", "-W", "-a", "com.oplus.action.VIDEO_CAMERA",
        "-p", "com.oplus.camera", "--ei", "android.intent.extra.videoQuality", "11",
        "--ei", "android.intent.extra.videoBitrate", "25000000"],
    ], a
    print("Status: ok")
else:
    raise AssertionError(a)
"""

@unittest.skipIf(os.name == "nt", "El ADB simulado utiliza un lanzador POSIX")
class TestCLI(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.adb = self.root / "adb-simulado"
        self.adb.write_text(FAKE, encoding="utf-8")
        self.adb.chmod(0o700)

    def cli(self, *args, inputs="SI\n", **override):
        return subprocess.run([sys.executable, str(SCRIPT), "--adb", str(self.adb), *args],
                              cwd=self.root, input=inputs, capture_output=True, text=True,
                              env={**os.environ, **override}, timeout=10)

    def test_inventory_no_change(self):
        r = self.cli("inventario")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn(PACKAGE + ": presente", r.stdout)
        self.assertFalse((self.root / "fake-state").exists())

    def test_restore_default_and_explicit(self):
        for previous in ("0", "1"):
            with self.subTest(previous=previous):
                (self.root / "fake-state").write_text(previous)
                dest = previous + ".json"
                r = self.cli("desactivar", PACKAGE, "--respaldo", dest)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual((self.root / "fake-state").read_text(), "3")
                r = self.cli("restaurar", dest)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual((self.root / "fake-state").read_text(), previous)

    def test_invalid_target_cancel_multiple_and_other_model(self):
        for options, env in ((("desactivar", "com.oplus.themestore"), {}),
                             (("inventario",), {"FAKE_MULTI": "1"}),
                             (("inventario",), {"FAKE_MODEL": "OTHER"}),
                             (("desactivar", PACKAGE), {"inputs": "NO\n"})):
            self.assertNotEqual(self.cli(*options, **env).returncode, 0)
        self.assertFalse((self.root / "fake-state").exists())
        self.assertFalse((self.root / "respaldo-app.json").exists())

    def test_other_device_and_refused_operation(self):
        r = self.cli("desactivar", PACKAGE, FAKE_REFUSE="1")
        self.assertNotEqual(r.returncode, 0)
        self.assertTrue((self.root / "respaldo-app.json").exists())
        self.assertFalse((self.root / "fake-state").exists())
        r = self.cli("restaurar", "respaldo-app.json", FAKE_SERIAL="OTHER")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("no corresponde", r.stderr)

    def test_camera_correct_arguments(self):
        r = self.cli("camara")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Abrir la cámara no certifica QHD60", r.stdout)
        self.assertFalse((self.root / "fake-state").exists())
