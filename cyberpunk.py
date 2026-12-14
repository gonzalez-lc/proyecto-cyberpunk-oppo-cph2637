#!/usr/bin/env python3
"""Herramientas para el OPPO Reno12 F 5G CPH2637. Python 3.9+ y ADB oficial."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

MODEL = "CPH2637"
BUILD = "16.0.5.1301(EX01)"
# Candidatos del historial, NUNCA una selección automática para desactivar.
GROUPS = {
    "Operador y Claro": (
        "com.telcel.contenedor", "com.speedymovil.wire", "com.telcel.imk",
        "com.dla.android", "com.clarodrive.android", "com.globalhitss.claro.pay",
        "com.rbt.android", "com.gameloft.android.gdc", "com.dti.amx",
    ),
    "Comerciales": (
        "com.facebook.system", "com.facebook.appmanager", "com.facebook.services",
        "com.amazon.mShop.android.shopping", "com.amazon.appmanager",
        "com.handmark.expressweather", "com.einnovation.temu",
        "com.fintech.life", "com.king.candycrushsaga",
        "com.soulcompany.bubbleshooter.relaxing", "com.vitastudio.mahjong",
        "com.easybrain.crossword.puzzles", "ball.sort.puzzle.color.sorting.bubble.games",
        "com.block.juggle", "com.oakever.arrows", "wool.match.color.sort.jam.puzzle",
    ),
    "Opcionales ColorOS y lectores": (
        "com.heytap.pictorial", "com.heytap.browser", "com.heytap.music",
        "com.coloros.video", "com.oplus.member", "andes.oplus.documentsreader",
        "all.documentreader.filereader.office.viewer", "com.coloros.musiclink",
        "com.oneplus.brickmode",
    ),
}
CANDIDATES = {p for group in GROUPS.values() for p in group}
OBSERVED_ONLY = {
    "com.claro.claromusica.latam": "candidato histórico, resultado individual no confirmado",
    "com.oppo.quicksearchbox": "se restauró el buscador de OPPO",
    "com.coloros.assistantscreen": "Shelf: se rechazó la desinstalación",
    "com.oplus.themestore": "Tienda de temas: se rechazó la desinstalación",
    "calculatorlock.calculatorvault.photovault.hider": "bóveda: exporta tus datos desde la app",
}
RESTORE = {0: "default-state", 1: "enable"}

def run(adb, *command):
    r = subprocess.run([*adb, *command], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=45)
    if r.returncode or re.search(r"(?im)^\s*(?:error:|failure\b|exception\b)", r.stdout + "\n" + r.stderr):
        raise ValueError("ADB no pudo completar " + " ".join(command[:3]))
    return r.stdout.strip()

def packages(adb, *flags):
    out = run(adb, "shell", "pm", "list", "packages", *flags, "--user", "0")
    lines = out.splitlines()
    if any(not re.fullmatch(r"package:[A-Za-z0-9_.]+", s) for s in lines):
        raise ValueError("Formato de lista no reconocido; no se continúa.")
    return {s.removeprefix("package:") for s in lines}

def state(adb, package):
    out = run(adb, "shell", "dumpsys", "package", package)
    m = re.search(r"(?m)^\s*User 0:[^\n]*\benabled=(\d+)\b", out)
    if not m:
        raise ValueError("No se pudo confirmar el estado anterior para el usuario 0.")
    return int(m.group(1))

def confirm():
    if input("Escribe SI para continuar: ").strip() != "SI":
        raise ValueError("Cancelado. No se cambió el teléfono.")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--adb", default="adb", help="Ruta a adb o adb.exe; por defecto, se busca en PATH")
    subs = ap.add_subparsers(dest="action", required=True)
    subs.add_parser("inventario", help="Muestra solo paquetes conocidos. No cambia el teléfono.")
    dis = subs.add_parser("desactivar", help="Desactiva un candidato, conserva datos y genera respaldo de estado.")
    dis.add_argument("paquete", choices=sorted(CANDIDATES))
    dis.add_argument("--respaldo", type=Path, default=Path("respaldo-app.json"))
    res = subs.add_parser("restaurar", help="Recupera el estado anterior de la app en el mismo equipo.")
    res.add_argument("respaldo", type=Path)
    subs.add_parser("camara", help="Abre la cámara original. La grabación y verificación son manuales.")
    a = ap.parse_args()

    rows = run([a.adb], "devices").splitlines()
    devices = [line.split() for line in rows if "\t" in line]
    if len(devices) != 1 or len(devices[0]) != 2 or devices[0][1] != "device":
        raise ValueError("Conecta y autoriza solo un dispositivo Android por USB.")
    serial = devices[0][0]
    adb = [a.adb, "-s", serial]
    model = run(adb, "shell", "getprop", "ro.product.model")
    build = run(adb, "shell", "getprop", "ro.build.version.incremental")
    display_build = run(adb, "shell", "getprop", "ro.build.display.id")
    print(f"Modelo: {model} / compilación: {build} / {display_build}")
    if model != MODEL:
        raise ValueError("Modelo fuera de alcance; no se hicieron cambios.")
    # Algunas versiones exponen una numeración interna distinta a Ajustes.
    if a.action != "inventario" and not any(BUILD in p for p in (build, display_build)):
        print("ADB no mostró la versión comercial. En Ajustes > Acerca del dispositivo, comprueba la versión completa.")
        if input(f"Si ves exactamente {BUILD}, escríbela; de lo contrario pulsa Enter: ").strip() != BUILD:
            raise ValueError("Compilación sin confirmar. Usa solo inventario.")
    binding = hashlib.sha256(serial.encode()).hexdigest()
    if a.action == "camara":
        print("Antes: ajusta Video normal a 1080p/60, elige el códec y detén cualquier grabación.")
        confirm()
        run(adb, "shell", "am", "force-stop", "com.oplus.camera")
        print(run(adb, "shell", "am", "start", "-W", "-a", "com.oplus.action.VIDEO_CAMERA",
                  "-p", "com.oplus.camera", "--ei", "android.intent.extra.videoQuality", "11",
                  "--ei", "android.intent.extra.videoBitrate", "25000000"))
        print("Graba y mide el MP4 según docs/camara.md. Abrir la cámara no certifica QHD60.")
        return
    present = packages(adb)
    if not present:
        raise ValueError("No se pudo validar el inventario del usuario principal.")
    disabled = packages(adb, "-d")
    if a.action == "inventario":
        for group, values in (*GROUPS.items(), ("Solo inventario: no tocar", OBSERVED_ONLY)):
            print(f"\n{group}")
            for p in values:
                status = "desactivado" if p in disabled else "presente" if p in present else "no listado"
                print(f"  {p}: {status}")
        return
    if a.action == "desactivar":
        p = a.paquete
        if p not in present or p in disabled:
            raise ValueError("El paquete no está presente y habilitado. No se hicieron cambios.")
        old = state(adb, p)
        if old not in RESTORE:
            raise ValueError("Estado previo no compatible con la restauración.")
        print(f"Se desactivará solo {p}. No se borrarán sus datos.")
        confirm()
        with a.respaldo.open("x", encoding="utf-8") as f:
            json.dump({"schema": 1, "model": model, "build": build, "display": display_build,
                       "device": binding, "package": p, "state": old}, f)
        print(f"Respaldo local guardado: {a.respaldo}. No lo publiques.")
        run(adb, "shell", "pm", "disable-user", "--user", "0", p)
        if p not in packages(adb, "-d"):
            raise ValueError("No se comprobó la desactivación. Revisa el estado antes de intentar otra acción.")
        print(f"Desactivado: {p}. Prueba las funciones que usas antes de seguir.")
        return
    data = json.loads(a.respaldo.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Formato de respaldo inválido.")
    p, old = data.get("package"), data.get("state")
    if (data.get("schema"), data.get("model"), data.get("build"),
            data.get("display"), data.get("device")) != (1, model, build, display_build, binding):
        raise ValueError("El respaldo no corresponde a este equipo y compilación.")
    if not isinstance(p, str) or p not in CANDIDATES or type(old) is not int or old not in RESTORE or p not in present:
        raise ValueError("El respaldo no es válido para un paquete presente y permitido.")
    if p not in disabled or state(adb, p) != 3:
        raise ValueError("El paquete no está en estado disabled-user; no se sobrescribe su estado actual.")
    print(f"Se restaurará {p} a su estado previo ({old}).")
    confirm()
    run(adb, "shell", "pm", RESTORE[old], "--user", "0", p)
    if state(adb, p) != old or p in packages(adb, "-d"):
        raise ValueError("No se comprobó el estado anterior; revisa el paquete.")
    print(f"Restaurado: {p}")

if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError, EOFError) as exc:
        print("Se detuvo:", exc, file=sys.stderr)
        sys.exit(1)
