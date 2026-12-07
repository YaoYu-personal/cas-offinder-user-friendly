"""Download a genome and tell the app where it is.

Double-click 2-GET-GENOME.bat to run this. You pick human or mouse, it
downloads the genome file (about 800 MB) into a genomes folder next to this
script, shows a percentage while it goes, and saves the path so the app
already knows about it.

You only do this once per species. If the download is interrupted, run it
again and it carries on from where it stopped rather than starting over.
"""

import json
import os
import shutil
import ssl
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DEST_DIR = os.path.join(HERE, "genomes")
GENOMES_JSON = os.path.join(HERE, "offinder-web", "genomes.json")

CHOICES = [
    {
        "key": "1",
        "id": "hg38",
        "label": "Human  (GRCh38 / hg38)",
        "file": "hg38.2bit",
        "url": "https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/hg38.2bit",
        "about_mb": 797,
    },
    {
        "key": "2",
        "id": "mm39",
        "label": "Mouse  (GRCm39 / mm39)",
        "file": "mm39.2bit",
        "url": "https://hgdownload.soe.ucsc.edu/goldenPath/mm39/bigZips/mm39.2bit",
        "about_mb": 780,
    },
]


def human(n):
    mb = n / (1024.0 * 1024.0)
    if mb < 1:
        return "%.0f KB" % (n / 1024.0)
    if mb < 10:
        return "%.1f MB" % mb
    return "%.0f MB" % mb


def ask():
    print("Which genome do you want to search in?")
    print("")
    for c in CHOICES:
        print("  %s)  %s   about %d MB" % (c["key"], c["label"], c["about_mb"]))
    print("  q)  quit")
    print("")
    while True:
        try:
            answer = input("Type 1, 2 or q and press Enter: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            # no keyboard, or Ctrl+C: leave quietly instead of a wall of red
            print("")
            print("Nothing chosen, so nothing was downloaded.")
            return None
        if answer in ("q", "quit", "exit"):
            print("Nothing was downloaded.")
            return None
        for c in CHOICES:
            if answer == c["key"]:
                return c
        print("That was not one of the choices. Try again.")


def download(url, path):
    """Download url to path, carrying on from a part-finished file."""
    done = os.path.getsize(path) if os.path.exists(path) else 0
    headers = {"User-Agent": "cas-offinder-setup"}
    if done:
        print("Found %s already downloaded - carrying on from there."
              % human(done))
        headers["Range"] = "bytes=%d-" % done

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=120) as resp:
        if done and resp.status != 206:
            # the server ignored the resume request: start over
            print("The server cannot carry on from a part-finished file, so "
                  "this starts again from the beginning.")
            done = 0
        total = resp.headers.get("Content-Length")
        total = (int(total) + done) if total else 0
        mode = "ab" if done else "wb"
        started = time.time()
        start_bytes = done
        last = 0.0
        with open(path, mode) as out:
            while True:
                chunk = resp.read(1024 * 256)
                if not chunk:
                    break
                out.write(chunk)
                done += len(chunk)
                now = time.time()
                if now - last > 0.5:
                    last = now
                    if total:
                        pct = 100.0 * done / total
                        elapsed = now - started
                        # only this run's bytes, or a resumed download
                        # reports a speed it never had
                        speed = (done - start_bytes) / max(elapsed, 0.001)
                        if elapsed < 2.5:
                            # too early for the speed to mean anything, and a
                            # wild figure that then changes looks broken
                            sys.stdout.write("\r  %5.1f%%  of %s          "
                                             % (pct, human(total)))
                        else:
                            left = (total - done) / speed if speed else 0
                            sys.stdout.write(
                                "\r  %5.1f%%  of %s   about %d min left   "
                                % (pct, human(total), left / 60 + 0.5))
                    else:
                        sys.stdout.write("\r  %s downloaded   " % human(done))
                    sys.stdout.flush()
    sys.stdout.write("\r" + " " * 60 + "\r")
    return done


def remember(genome_id, path):
    """Write the path into the app's saved settings."""
    genomes = None
    if os.path.isfile(GENOMES_JSON):
        try:
            with open(GENOMES_JSON) as fh:
                genomes = json.load(fh)
        except Exception:
            genomes = None
    if not isinstance(genomes, list) or not genomes:
        genomes = [
            {"id": "hg38", "name": "Human (GRCh38/hg38)", "species": "human",
             "path": "", "gtf": ""},
            {"id": "mm39", "name": "Mouse (GRCm39/mm39)", "species": "mouse",
             "path": "", "gtf": ""},
        ]
    for g in genomes:
        if g.get("id") == genome_id:
            g["path"] = path
            break
    else:
        genomes.append({"id": genome_id, "name": genome_id,
                        "species": "", "path": path, "gtf": ""})
    folder = os.path.dirname(GENOMES_JSON)
    if not os.path.isdir(folder):
        print("Could not find the offinder-web folder, so the path was not "
              "saved.")
        print("Type it into the app's Genome box instead: %s" % path)
        return
    with open(GENOMES_JSON, "w") as fh:
        json.dump(genomes, fh, indent=2)
    print("The app now knows where the genome is. Nothing to type in.")


def main():
    print("Genome download")
    print("===============")
    print("")
    print("The tool searches real DNA, so it needs the genome of the species")
    print("you work on. This is a big download and you only do it once.")
    print("")

    choice = ask()
    if not choice:
        return 0

    if not os.path.isdir(DEST_DIR):
        os.makedirs(DEST_DIR)
    path = os.path.join(DEST_DIR, choice["file"])
    expected = choice["about_mb"] * 1024 * 1024

    if os.path.isfile(path) and os.path.getsize(path) > expected * 0.95:
        print("")
        print("%s is already downloaded (%s)."
              % (choice["file"], human(os.path.getsize(path))))
        remember(choice["id"], path)
        return 0

    print("")
    print("Downloading %s from UCSC." % choice["file"])
    print("It is about %d MB, so this takes a while. You can leave it running"
          % choice["about_mb"])
    print("and do something else; it carries on if you have to stop it.")
    print("")
    try:
        got = download(choice["url"], path)
    except (urllib.error.URLError, ssl.SSLError, OSError) as exc:
        print("")
        print("The download stopped: %s" % exc)
        print("Run this again and it will carry on from where it got to.")
        print("If it keeps failing, your network may block the download - "
              "step 5 of")
        print("README.md has the link so you can download it in a browser "
              "instead.")
        return 1
    except KeyboardInterrupt:
        print("")
        print("Stopped. Run this again to carry on from where it got to.")
        return 1

    print("Downloaded %s to %s" % (human(got), path))
    if got < expected * 0.9:
        print("")
        print("That is smaller than expected (about %d MB), so the file is "
              "probably incomplete." % choice["about_mb"])
        print("Run this again to finish it before you search.")
        return 1
    remember(choice["id"], path)
    print("")
    print("Done. Start the app with 3-START-APP.bat.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
