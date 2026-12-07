"""Step 1 of the setup: fetch the search program and check this computer.

Double-click 1-SETUP.bat to run this. It does three things:

  1. checks that Python is new enough,
  2. downloads cas-offinder.exe (about 190 KB) from the official
     Cas-OFFinder release and puts it in this folder,
  3. runs the same checks as check-setup.py, so you can see what is ready.

It needs the internet once, and nothing else. Run it again any time; it
skips what is already done.
"""

import os
import shutil
import ssl
import sys
import tempfile
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "cas-offinder.exe")
URL = ("https://github.com/snugel/cas-offinder/releases/download/2.4.1/"
       "cas-offinder_windows_x86-64.zip")


def main():
    print("Setting up the off-target finder")
    print("===============================")
    print("")

    v = sys.version_info
    if v < (3, 8):
        print("Python %d.%d is too old. The app needs Python 3.8 or newer."
              % (v.major, v.minor))
        print("Install the latest Python from "
              "https://www.python.org/downloads/ and tick")
        print("'Add python.exe to PATH' on the first screen, then run this "
              "again.")
        return 1
    print("Python %d.%d.%d - fine." % (v.major, v.minor, v.micro))

    if os.path.isfile(EXE):
        print("The search program is already here (%s)." % EXE)
    else:
        print("")
        print("Downloading the search program (about 190 KB) from")
        print("  " + URL)
        tmpdir = tempfile.mkdtemp(prefix="casoff-dl-")
        zip_path = os.path.join(tmpdir, "cas-offinder.zip")
        try:
            with urllib.request.urlopen(URL, timeout=120) as resp, \
                    open(zip_path, "wb") as out:
                shutil.copyfileobj(resp, out)
            with zipfile.ZipFile(zip_path) as zf:
                names = [n for n in zf.namelist()
                         if n.lower().endswith("cas-offinder.exe")]
                if not names:
                    print("The download did not contain cas-offinder.exe.")
                    print("Download it by hand instead - step 4 of README.md.")
                    return 1
                with zf.open(names[0]) as src, open(EXE, "wb") as dst:
                    shutil.copyfileobj(src, dst)
            print("Saved it as %s" % EXE)
        except (urllib.error.URLError, ssl.SSLError, OSError) as exc:
            print("")
            print("The download failed: %s" % exc)
            print("This is usually no internet, or a company network that "
                  "blocks GitHub.")
            print("You can do this step by hand instead - step 4 of "
                  "README.md tells you how.")
            return 1
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)

    print("")
    print("Now checking the rest of the setup.")
    print("")
    check = os.path.join(HERE, "check-setup.py")
    if os.path.isfile(check):
        with open(check) as fh:
            code = fh.read()
        g = {"__name__": "__main__", "__file__": check}
        exec(compile(code, check, "exec"), g)
        # a MISSING line means setup is not finished, so say so rather than
        # printing "setup finished". A genome is still to come at this point,
        # which is normal, so it does not count here.
        if g.get("problems"):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
