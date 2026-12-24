#!/usr/bin/env python3
"""The new Telecomanda page (telecomanda/pagina/telecomanda.html, C-211 / T0-d) against TODAY's real OS in QEMU.

Lab side of telecomanda/predare/T0-d-laborator-tuf.md, steps 1-3: a test copy of the relay (telecomanda/simulator/
releu_proba.py = laborator-tuf/releu/releu.py unchanged + the page with its CSP), the real OS in QEMU with
`telecomanda` started by its automatic list (`telecomanda 60` + `ramai`), and a bridge that dials the relay as the OS (as proba-pagina.py --os-real).
The browser part is done by hand (the in-app browser, Firefox): this program prints the page's address, keeps
everything up and restarts QEMU on demand. The real relay (the service) and its page are not touched; everything on
127.0.0.1; a fresh random key on a copy of the disk, thrown away at the end.

  proba-telecomanda-noua.py --repo DIR --lucru DIR
      DIR/adresa      the page's address (written when the OS is up)
      DIR/cheie       the key of this run (test key, made here)
      touch DIR/reporneste   QEMU is stopped and started again (step 3: the page must come back by itself)
      touch DIR/gata         everything is stopped
QEMU runs under the lab's port lock, like every test on fixed ports.
"""
import argparse
import asyncio
import fcntl
import os
import secrets
import shutil
import socket
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HUB = os.path.dirname(os.path.dirname(HERE))
LOCK = os.path.expanduser("~/laborator-ci/lucru/locks/ports.lock")
OS_PORT = 12324


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def say(work, line):
    line = f"{time.strftime('%H:%M:%S')} {line}"
    print(line, flush=True)
    with open(os.path.join(work, "jurnal-proba.txt"), "a") as f:
        f.write(line + "\n")


def qemu_args(repo, build, disk):
    """The repo's own QEMU arguments (tools/qemu-common.sh), for the normal ISO, with the test copy as the SATA disk
    (as tools/test.sh does with `disk=`)."""
    script = (f'source "{repo}/tools/qemu-common.sh"; find_ovmf; export DISK_IMG="{disk}"; '
              f'qemu_args "{build}/cyber-universe.iso"')
    out = subprocess.run(["bash", "-c", script], capture_output=True, text=True, check=True).stdout
    return [a for a in out.split("\n") if a]


def start_qemu(work, args, stick):
    serial = os.path.join(work, "serial.log")
    open(serial, "a").close()
    p = subprocess.Popen(["qemu-system-x86_64", *args, "-display", "none", "-serial", f"file:{serial}.tmp",
                          "-device", "qemu-xhci", "-drive", f"if=none,id=stk,format=raw,snapshot=off,file={stick}",
                          "-device", "usb-storage,drive=stk",
                          # QMP (a socket in the work dir): `screendump` lets the lab read the one-time control
                          # password the OS shows only on its own screen, as a person in front of it would.
                          "-qmp", f"unix:{os.path.join(work, 'qmp.sock')},server,nowait",
                          "-nic", f"user,model=e1000e,hostfwd=tcp:127.0.0.1:{OS_PORT}-:2324"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return p


def wait_started(work, timeout=240):
    tmp = os.path.join(work, "serial.log.tmp")
    end = time.time() + timeout
    while time.time() < end:
        try:
            if b"telecomanda: pornit" in open(tmp, "rb").read():
                return True
        except OSError:
            pass
        time.sleep(1)
    return False


def keep_serial(work):
    """QEMU truncates its serial file at each start: what it wrote is added to serial.log before a restart."""
    tmp = os.path.join(work, "serial.log.tmp")
    if os.path.exists(tmp):
        with open(os.path.join(work, "serial.log"), "ab") as out, open(tmp, "rb") as f:
            out.write(f.read())
        os.remove(tmp)


async def bridge_forever(work, osp, stop):
    """Dials the relay as the OS; on PERECHE passes bytes to the OS's telecomanda; then dials again (a restart of
    QEMU ends one pairing; the next one starts when the page comes back)."""
    while not stop.is_set():
        try:
            r, w = await asyncio.open_connection("127.0.0.1", osp)
            w.write(b"GET /os HTTP/1.1\r\nHost: releu.test\r\nUpgrade: cyber-releu/1\r\nConnection: Upgrade\r\n\r\n")
            await w.drain()
            await r.readuntil(b"\r\n\r\n")
            while True:
                ln = (await r.readline()).strip()
                if ln == b"ping":
                    w.write(b"pong\n")
                    await w.drain()
                elif ln == b"PERECHE":
                    break
                elif not ln and r.at_eof():
                    raise ConnectionError("releul a inchis")
            try:
                r2, w2 = await asyncio.open_connection("127.0.0.1", OS_PORT)
            except OSError:
                say(work, "punte: PERECHE, dar OS-ul nu raspunde inca")
                w.close()
                await asyncio.sleep(2)
                continue
            say(work, "punte: pagina legata de OS")

            async def pipe(a, b):
                try:
                    while True:
                        d = await a.read(65536)
                        if not d:
                            break
                        b.write(d)
                        await b.drain()
                except (ConnectionError, OSError):
                    pass
                b.close()

            await asyncio.gather(pipe(r, w2), pipe(r2, w))
            say(work, "punte: sesiunea s-a inchis")
        except (OSError, ConnectionError, asyncio.IncompleteReadError) as e:
            await asyncio.sleep(1)
            if not isinstance(e, asyncio.IncompleteReadError):
                continue


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="the OS checkout with tools/build.sh already run")
    ap.add_argument("--lucru", required=True)
    a = ap.parse_args()
    work, build = a.lucru, os.path.join(a.repo, "build")
    os.makedirs(work, exist_ok=True)
    key = secrets.token_urlsafe(32)
    with open(os.path.join(work, "cheie"), "w") as f:
        f.write(key + "\n")
    os.chmod(os.path.join(work, "cheie"), 0o600)
    disk = os.path.join(work, "disk.img")
    shutil.copy(os.path.join(build, "disk.img"), disk)
    env = dict(os.environ, MTOOLS_SKIP_CHECK="1")
    with open(os.path.join(work, "teste.txt"), "w") as f:
        # `telecomanda 60` starts the remote screen after the list; `ramai` keeps the OS on with no restart after it.
        f.write("telecomanda 60\nramai\nuptime\n")
    with open(os.path.join(work, "cyber.rw"), "w") as f:
        f.write("scriere permisa\n")
    # The own disk (SATA) has cyber.rw and the key (/disk/telecomanda.cheie); the stick (/usb), as tools/test.sh's
    # `stick=`, a copy of the test disk with cyber.rw and the automatic list (/usb/auto/teste.txt, normal builds).
    stick = os.path.join(work, "stick.img")
    shutil.copy(os.path.join(build, "disk.img"), stick)
    for args in (["mcopy", "-o", "-i", disk + "@@1M", os.path.join(work, "cyber.rw"), "::/cyber.rw"],
                 ["mcopy", "-o", "-i", disk + "@@1M", os.path.join(work, "cheie"), "::/telecomanda.cheie"],
                 ["mcopy", "-o", "-i", stick + "@@1M", os.path.join(work, "cyber.rw"), "::/cyber.rw"],
                 ["mmd", "-i", stick + "@@1M", "::/auto"],
                 ["mcopy", "-o", "-i", stick + "@@1M", os.path.join(work, "teste.txt"), "::/auto/teste.txt"]):
        subprocess.run(args, env=env, capture_output=True, check=True)
    osp, telp = free_port(), free_port()
    relay = subprocess.Popen([sys.executable, os.path.join(HUB, "telecomanda", "simulator", "releu_proba.py"),
                              "--os-port", str(osp), "--telefon-port", str(telp),
                              "--jurnal", os.path.join(work, "jurnal-releu.txt")], stdout=subprocess.DEVNULL)
    lock = open(LOCK, "w")
    fcntl.flock(lock, fcntl.LOCK_EX)
    args = qemu_args(a.repo, build, disk)
    q = start_qemu(work, args, stick)
    stop = threading.Event()
    threading.Thread(target=lambda: asyncio.run(bridge_forever(work, osp, stop)), daemon=True).start()
    try:
        if not wait_started(work):
            say(work, "telecomanda nu a pornit in OS")
            return 1
        say(work, "OS-ul a pornit telecomanda")
        with open(os.path.join(work, "adresa"), "w") as f:
            f.write(f"http://127.0.0.1:{telp}/telecomanda.html\n")
        while not os.path.exists(os.path.join(work, "gata")):
            time.sleep(0.5)
            if os.path.exists(os.path.join(work, "reporneste")):
                os.remove(os.path.join(work, "reporneste"))
                say(work, "QEMU oprit (pasul 3)")
                q.kill()
                q.wait()
                keep_serial(work)
                # The OS renamed its list after running it (teste-facut-*): the same list goes back on the stick,
                # so the restarted OS starts the remote screen again by itself.
                subprocess.run(["mcopy", "-o", "-i", stick + "@@1M", os.path.join(work, "teste.txt"), "::/auto/teste.txt"],
                               env=env, capture_output=True, check=True)
                time.sleep(3)
                q = start_qemu(work, args, stick)
                ok = wait_started(work)
                say(work, "QEMU pornit din nou; " + ("OS-ul a pornit telecomanda" if ok else "telecomanda NU a pornit"))
    finally:
        stop.set()
        q.kill()
        q.wait()
        keep_serial(work)
        relay.terminate()
        relay.wait(5)
        os.remove(disk)
        os.remove(stick)
        say(work, "gata: QEMU si releul de proba oprite, discurile de proba sterse")
    return 0


if __name__ == "__main__":
    sys.exit(main())
