"""Check that everything the off-target app needs is in place.

Run this before you run the app for the first time, or any time something
does not work. It changes nothing on your computer: it only looks around and
tells you, in plain words, what is ready and what is still missing.

How to run it (in the black Command Prompt window):

    python check-setup.py

Every line starts with OK, MISSING or NOTE.
"""

import json
import os
import platform
import re
import socket
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, "offinder-web")

problems = []
notes = []
genome_ready = False


def ok(msg):
    print("OK       " + msg)


def missing(msg, fix):
    print("MISSING  " + msg)
    print("         What to do: " + fix)
    problems.append(msg)


def note(msg):
    print("NOTE     " + msg)
    notes.append(msg)


def header(msg):
    print("")
    print("-- " + msg + " " + "-" * max(0, 60 - len(msg)))


print("Cas-OFFinder app setup check")
print("============================")
print("Computer: %s %s (%s)" % (platform.system(), platform.release(),
                                platform.machine()))

# ---------------------------------------------------------------- Python ----
header("Python")

v = sys.version_info
if v < (3, 8):
    missing("Python %d.%d is too old; the app needs 3.8 or newer."
            % (v.major, v.minor),
            "Install the latest Python from https://www.python.org/downloads/ "
            "and tick 'Add python.exe to PATH' on the first screen.")
else:
    ok("Python %d.%d.%d - new enough (3.8 or newer is needed)."
       % (v.major, v.minor, v.micro))
    ok("Running from: %s" % sys.executable)

# ------------------------------------------------------------- app files ----
header("App files")

needed = ["server.py", "engine.py", "scores.py", "index.html"]
have_all = True
for name in needed:
    if not os.path.isfile(os.path.join(WEB, name)):
        have_all = False
if have_all:
    ok("The app's files are all here, in the offinder-web folder.")
else:
    missing("Some of the app's files are not in the offinder-web folder "
            "next to this script.",
            "Run this script from inside the folder you downloaded from "
            "GitHub, the one that contains a folder called offinder-web. "
            "If files really are missing, download the project again.")

# ------------------------------------------------------- search program -----
header("The search program (cas-offinder)")

binary = None
if WEB not in sys.path:
    sys.path.insert(0, WEB)
try:
    import engine  # noqa: E402  (imported late on purpose)
except Exception as exc:
    engine = None
    note("Could not load the app's own code to look for cas-offinder (%s). "
         "The rest of the checks still work." % exc)

env_bin = os.environ.get("CASOFFINDER_BIN")
if env_bin:
    note("The CASOFFINDER_BIN setting points at: %s" % env_bin)

if engine is not None:
    try:
        binary = engine.find_binary()
    except Exception as exc:
        note("Looking for cas-offinder failed: %s" % exc)
else:
    # the app's own code could not be loaded, so look in the obvious places
    # ourselves rather than reporting the search program as missing when it
    # is sitting right here
    for candidate in (env_bin, os.path.join(HERE, "cas-offinder.exe"),
                      os.path.join(HERE, "cas-offinder"),
                      os.path.join(WEB, "cas-offinder.exe")):
        if candidate and os.path.isfile(candidate):
            binary = candidate
            break

if binary:
    ok("Found the search program: %s" % binary)
else:
    missing("The cas-offinder search program is not here.",
            "Download cas-offinder_windows_x86-64.zip from "
            "https://github.com/snugel/cas-offinder/releases/tag/2.4.1 , "
            "open the zip, and copy cas-offinder.exe into this folder - the "
            "one with the .bat files in it. Or just double-click "
            "1-SETUP.bat, which downloads it for you.")

# -------------------------------------------------- can it actually run? ----
if binary:
    header("Can the search program run on this computer?")
    try:
        proc = subprocess.run([binary], capture_output=True, text=True,
                              timeout=120)
        text = (proc.stdout or "") + (proc.stderr or "")
    except Exception as exc:
        text = ""
        missing("The search program would not start (%s)." % exc,
                "If the error mentions a missing VCRUNTIME140.dll or "
                "MSVCP140.dll, install the Microsoft Visual C++ "
                "Redistributable from "
                "https://aka.ms/vs/17/release/vc_redist.x64.exe and try "
                "again.")

    if text:
        m = re.search(r"Cas-OFFinder\s+v([0-9.]+)", text)
        if m:
            ok("The search program starts, and reports version %s."
               % m.group(1))
        devices = re.findall(
            r"\s*Type:\s*(\w+),\s*ID:\s*(\d+),\s*<(.+?)>\s*on\s*<(.+?)>", text)
        if devices:
            ok("It can see %d place%s to run the search:"
               % (len(devices), "" if len(devices) == 1 else "s"))
            letters = set()
            for typ, _id, dev, plat in devices:
                letters.add(typ[:1].upper())
                print("           %s  (%s) on %s" % (dev.strip(), typ, plat.strip()))
            if "G" in letters:
                note("The search will run on the graphics chip. That is "
                     "normal on a Windows laptop, and the app's Compute "
                     "dropdown is already set to it - nothing to change.")
            else:
                note("Available device letter(s): %s. The app's Compute "
                     "dropdown only offers what this computer has, so pick "
                     "whatever it offers." % ", ".join(sorted(letters)))
        elif "No OpenCL" in text or not m:
            missing("The search program runs but cannot see any device to "
                    "search on (this is the OpenCL driver).",
                    "Install your graphics driver from the laptop maker's "
                    "support page, or install the Intel CPU OpenCL runtime "
                    "from "
                    "https://www.intel.com/content/www/us/en/developer/articles/tool/opencl-drivers.html"
                    " . Section 'The search is not using the fast program' in "
                    "the guide explains this. The app still works without it, "
                    "but only for very small genomes.")

# ---------------------------------------------------------------- genome ----
header("Genome")

gpath = os.path.join(WEB, "genomes.json")
if not os.path.isfile(gpath):
    note("No genome has been set yet (that is normal before the first run). "
         "Double-click 2-GET-GENOME.bat to download one, or set the path "
         "by hand in the app's Genome box.")
else:
    try:
        with open(gpath) as fh:
            genomes = json.load(fh)
    except Exception as exc:
        genomes = []
        note("Could not read genomes.json (%s). Delete the file and the app "
             "will make a fresh one." % exc)
    found_any = False
    for g in genomes if isinstance(genomes, list) else []:
        name = g.get("name") or "(unnamed)"
        path = g.get("path") or ""
        if not path:
            note("%s: no file set yet." % name)
            continue
        if os.path.isfile(path):
            size = os.path.getsize(path) / (1024.0 ** 3)
            ok("%s: %s (%.1f GB)" % (name, path, size))
            genome_ready = True
            if size < 0.1:
                genome_ready = False
                note("%s is much smaller than a real genome (hg38.2bit is "
                     "about 0.8 GB). The download may have been cut short."
                     % name)
            found_any = True
        elif os.path.isdir(path):
            names = os.listdir(path)
            fa = [n for n in names
                  if n.lower().endswith((".fa", ".fasta", ".fna", ".2bit"))]
            if fa:
                ok("%s: folder %s with %d sequence file(s)."
                   % (name, path, len(fa)))
                found_any = True
                genome_ready = True
            else:
                missing("%s: the folder %s has no .fa, .fasta or .2bit files "
                        "in it." % (name, path),
                        "Point the genome path at the folder that actually "
                        "holds the chromosome files, or at a single .2bit "
                        "file.")
        else:
            missing("%s: nothing is at the path %s." % (name, path),
                    "The file may have moved, or the download is not "
                    "finished. Set the path again in the app's Genome "
                    "panel.")
        gtf = g.get("gtf") or ""
        if gtf and not os.path.isfile(gtf):
            missing("%s: the gene annotation file %s is not there."
                    % (name, gtf),
                    "Clear that box in the app, or set it to the GTF file "
                    "you downloaded. Gene names are optional.")
    if not found_any:
        note("No usable genome is set yet. Double-click 2-GET-GENOME.bat to "
             "download one.")

# ------------------------------------------------------------------ port ----
header("The app's door number (port 8765)")

sock = socket.socket()
try:
    sock.bind(("127.0.0.1", 8765))
    ok("Port 8765 is free, so the app can start.")
except OSError:
    note("Port 8765 is already in use. Most likely the app is already "
         "running: look for another black window, or open "
         "http://127.0.0.1:8765 in your browser. If you want a second copy, "
         "just double-click 3-START-APP.bat again - it notices and uses the "
         "next free address.")
finally:
    sock.close()

# --------------------------------------------------------------- summary ----
print("")
print("=" * 64)
if problems:
    print("Not ready yet. %d thing%s to fix, listed above as MISSING."
          % (len(problems), "" if len(problems) == 1 else "s"))
    print("Each MISSING line says what to do about it; work through them in "
          "order.")
elif not genome_ready:
    print("Everything is installed, but there is no genome to search in yet.")
    print("")
    print("    Double-click 2-GET-GENOME.bat")
    print("")
    print("That downloads one and tells the app where it is. After that the "
          "app is ready.")
else:
    print("Everything needed is in place.")
    print("")
    print("    Double-click 3-START-APP.bat")
    print("")
    print("That starts the app and opens it in your browser.")
if notes:
    print("")
    print("There %s also %d NOTE line%s above - those are not errors, just "
          "things worth knowing."
          % ("is" if len(notes) == 1 else "are", len(notes),
             "" if len(notes) == 1 else "s"))
print("=" * 64)
