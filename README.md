# Off-target finder — setup guide for Windows

This is a tool for finding CRISPR off-target sites. You type a guide sequence,
it searches a whole genome, and it shows you the sites that could be cut, with
scores, gene names, charts and a report you can save.

Everything runs on your own computer. Nothing is uploaded anywhere, and the tool
works without an internet connection once it is set up.

**You do not need Linux, WSL, or any knowledge of the command line.** It all runs
on ordinary Windows. This was tested end to end on a stock Windows 11 laptop:
Windows 11, Intel graphics, nothing special installed.

After the two installers in steps 1 and 2, the rest is **three files you
double-click, in order**:

| | |
|---|---|
| **1-SETUP.bat** | downloads the search engine and checks your computer — seconds |
| **2-GET-GENOME.bat** | downloads the genome — about 800 MB, once per species |
| **3-START-APP.bat** | starts the tool and opens it in your browser — this is the only one you use day to day |

**Time needed:** about 20 minutes of your attention, plus the genome download,
which you can leave running while you do something else.

---

## What you are installing, and why

| Thing | Why you need it |
|---|---|
| **Python** | The tool is written in Python. Python is the program that runs it. |
| **Git** | How you get a copy of this project onto your computer, and how you get updates later. |
| **cas-offinder.exe** | The actual search engine — it does the heavy work of scanning the genome. One small file, and `1-SETUP.bat` fetches it for you. |
| **A genome file** | The DNA sequence to search in — human, mouse, or whatever you work on. This is the big download. |

---

## Step 1 — Install Python

1. Go to <https://www.python.org/downloads/> and click the big yellow
   **Download Python** button.
2. Open the file you just downloaded.
3. **On the first screen, tick the box at the bottom that says
   "Add python.exe to PATH".** This matters. If you miss it, Windows will not
   know where Python is and later steps will fail with "python is not
   recognized".
4. Click **Install Now** and wait. Close the installer when it is done.

To check it worked: press the **Windows key**, type `cmd`, and press Enter. A
black window opens — this is the Command Prompt, where you type the commands in
this guide. Type this and press Enter:

```
python --version
```

You should see something like `Python 3.13.1`. Any version 3.8 or newer is fine.

> **If instead the Microsoft Store opens, or you see a message about
> "python was not found":** Windows is pointing at a placeholder rather than at
> real Python. Install Python again from python.org and make sure you tick
> "Add python.exe to PATH". Then close the black window and open a new one —
> an already-open window does not notice new installations.

## Step 2 — Install Git

Git is how you copy this project to your computer.

1. Go to <https://git-scm.com/download/win> and the download starts by itself
   (choose "64-bit Git for Windows Setup" if it asks).
2. Open the downloaded file and click **Next** on every screen, then **Install**.
   The default choices are all fine.

To check it worked, open a **new** Command Prompt window and type:

```
git --version
```

You should see something like `git version 2.55.0.windows.3`.

## Step 3 — Copy the project to your computer

In the Command Prompt window, type these three commands, one at a time, pressing
Enter after each. Copy them exactly.

```
cd %USERPROFILE%\Documents
```

*(This moves you into your Documents folder — the commands that follow will put
things there.)*

```
git clone https://github.com/YaoYu-personal/cas-offinder-user-friendly.git
```

*(This downloads the project. It takes a few seconds and prints a few lines.)*

```
cd cas-offinder-user-friendly
```

*(This moves you into the folder that was just created. Leave this window open —
the rest of the guide uses it.)*

You now have a folder at `C:\Users\<your name>\Documents\cas-offinder-user-friendly`.
You can open it in File Explorer and look at it.

## Step 4 — Run 1-SETUP.bat

Open the project folder in File Explorer (it is in your Documents folder, called
`cas-offinder-user-friendly`) and **double-click `1-SETUP.bat`**.

A black window opens and:

* downloads **cas-offinder.exe** — the program that does the actual searching,
  about 190 KB, from the official Cas-OFFinder release — and puts it in the
  folder for you;
* then prints a line for everything else it checked: `OK` for what is ready,
  `MISSING` for what is not, with what to do about it. The last line says either
  "Setup finished" or that something above needs fixing. A genome is still to
  come, so it is normal at this point for the genome line to say there is none
  yet.

It needs the internet for this one step, and it changes nothing else on your
computer. Press any key to close the window when you have read it.

> Windows may warn you about a downloaded program the first time it runs. The
> file comes from <https://github.com/snugel/cas-offinder>, the official
> Cas-OFFinder project.
>
> If your office network blocks GitHub, do this by hand instead: download
> <https://github.com/snugel/cas-offinder/releases/download/2.4.1/cas-offinder_windows_x86-64.zip>,
> right-click it → **Extract All…**, and copy the `cas-offinder.exe` you get
> into the project folder, next to the `.bat` files. That is all `1-SETUP.bat`
> does.

## Step 5 — Run 2-GET-GENOME.bat

The tool searches real DNA, so it needs the genome of the species you work on.
This is the big download, and you only ever do it once per species.

**Double-click `2-GET-GENOME.bat`.** It asks which genome you want:

```
  1)  Human  (GRCh38 / hg38)   about 797 MB
  2)  Mouse  (GRCm39 / mm39)   about 780 MB
  q)  quit
```

Type `1` and press Enter. It downloads the genome from UCSC — the standard
public source for genome sequence — into a `genomes` folder inside the project,
shows a percentage as it goes, and then saves the path so **the app already
knows where the genome is and you have nothing to type in**.

Expect 5–30 minutes depending on your connection. You can leave the window and
do something else. If the download is interrupted, or you close the window, just
run it again: it carries on from where it stopped instead of starting over. (If
you stop it with Ctrl+C, Windows then asks `Terminate batch job (Y/N)?` —
either answer is fine.)

> Prefer to download it in a browser? The file is
> <https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/hg38.2bit> (797 MB).
> Put it anywhere you like — for example `C:\genomes\hg38.2bit` — do not unzip
> or rename it, and type that path into the app's **Genome** box (see step 7).

## Step 6 — Run 3-START-APP.bat

**Double-click `3-START-APP.bat`.** Two things happen: a black window prints

```
Cas-OFFinder web app running at http://127.0.0.1:8765/
Press Ctrl+C to stop.
```

and your browser opens the tool by itself. If it does not, open your browser and
go to **<http://127.0.0.1:8765>**.

Two things to know about that black window:

* **Leave it open.** It *is* the app. Closing it stops the app, and the page in
  your browser stops working.
* To stop the app when you are finished, **close that window**. (Ctrl+C also
  works, but then Windows asks `Terminate batch job (Y/N)?` — answer `Y`.)

Nothing is published to the internet by this. `127.0.0.1` means "this computer
only"; nobody else can reach the page, and your sequences never leave your
machine.

## Step 7 — Check the genome is set (usually nothing to do)

In the app, the left-hand column starts with **Genome**. If you used
`2-GET-GENOME.bat`, the path is already filled in and the small dot next to the
dropdown is **green** — the genome was found, and there is nothing for you to do
here.

If the dot is red, or you downloaded the genome yourself in a browser:

1. In the dropdown, choose the species, e.g. **Human (GRCh38/hg38)**.
2. In the box labelled **Path to FASTA folder or .2bit file**, type where the
   file is, e.g. `C:\genomes\hg38.2bit`.
3. Click outside the box; the dot turns green when the file is found. Red means
   the path does not match — check it in File Explorer, including the `.2bit` on
   the end.

Whatever you set here is saved, so you only do it once.

**Gene annotation (optional, skip it the first time.)** If you also want each
hit labelled with the gene it falls in, see
[Adding gene names](#adding-gene-names-optional) at the end.

## Step 8 — Run your first search

1. In **Guides**, paste a guide sequence — the protospacer **without** the PAM,
   20 bases. If you have nothing to hand, this one is a well-known test guide:

   ```
   GAGTCCGAGCAGAAGAAGAA
   ```

2. Leave everything else alone. The preset is SpCas9 (NGG), the difference
   budget is 4, and **Compute** is already set to whatever your computer can
   actually use.
3. Click **Search for off-targets**.

The first search on a whole human genome takes a few minutes. The run log
underneath shows what is happening. When it finishes you get a summary, a
ranked shortlist of the most plausible off-targets, an alignment view, charts,
and a table you can filter and download as CSV or as a PDF report.

You are done. From now on, using the tool is just: double-click
**3-START-APP.bat**.

---

## If something goes wrong

**Double-click `WHATS-MISSING.bat` first** — it checks everything and prints, in
plain words, what is ready and what is not. It changes nothing. The failures
people actually hit, in order:

**"python is not recognized as an internal or external command"**
Python is not installed, or the "Add python.exe to PATH" box was not ticked in
Step 1. Install Python again from python.org with that box ticked, then close the
black window and open a new one.

**Typing `python` opens the Microsoft Store**
Same cause: Windows is pointing at a placeholder instead of real Python. Install
from python.org as in Step 1.

**"git is not recognized"**
Git is not installed (Step 2), or the window was open before you installed it.
Open a new Command Prompt window.

**"No cas-offinder executable found" in the app**
`cas-offinder.exe` is not in the project folder. Run `1-SETUP.bat` again and read
what it says; if the download failed, the box in Step 4 tells you how to do it by
hand. The file belongs next to the `.bat` files, not inside the zip and not
inside `offinder-web`.

**"No OpenCL device of type 'C' is available on this machine"**
The search engine uses your graphics chip or processor through something called
OpenCL, and the one it was asked for is not there. In the app, the **Compute**
dropdown only offers what your computer actually has, so simply pick the one it
offers (usually **GPU**) and search again. If the dropdown is empty and the badge
at the top right says 0 OpenCL devices, update your graphics driver from your
laptop maker's support page and restart; on a machine with no usable graphics
driver, install Intel's CPU OpenCL runtime from
<https://www.intel.com/content/www/us/en/developer/articles/tool/opencl-drivers.html>.

**"No binary available — using the built-in Python search"**
The app did not find `cas-offinder.exe` and fell back to its own slow search.
That is fine for a plasmid or one small chromosome, and far too slow for a whole
genome — it will look like it has hung. Run `1-SETUP.bat` again.

**A missing `VCRUNTIME140.dll` or `MSVCP140.dll`**
A Windows support library that some machines lack. Install it from
<https://aka.ms/vs/17/release/vc_redist.x64.exe>, then try again.

**"Genome path does not exist"**
The path in the Genome box does not match the file. Easiest fix: run
`2-GET-GENOME.bat`, which sets the path for you. By hand: in File Explorer open
the folder, click once on the file, click the address bar to see the full path,
and make the box match it exactly — including `.2bit` at the end.

**The genome download stops part way, or the file is smaller than 797 MB**
Run `2-GET-GENOME.bat` again; it carries on from where it stopped. It also warns
you if the file ended up too small to be the real genome.

**The page says the genome dot is green but the search finds nothing at all**
Check the guide sequence is the protospacer **without** the PAM, and that all
guides in the box are the same length. The tool requires equal-length guides.

**The browser shows "can't reach this page"**
The app is not running. Look for the black window; if it is gone, start the app
again (Step 6). If a window is open, check the address it printed — if you
started the app twice, the second copy is on a different address, such as
`http://127.0.0.1:8766`.

**You started the app twice, or something else is on the same address**
`3-START-APP.bat` notices and says so, then starts that copy on the next free
address — read the line it prints and use that address. If you only want one
copy, close the extra window and use <http://127.0.0.1:8765>. (This also comes
up if you have another copy of the tool running elsewhere on the machine, for
example inside WSL.)

**The search runs for a very long time**
A whole-genome search takes minutes, not seconds, and a wider setting costs a
lot: raising the difference budget from 4 to 5 took one guide from 3,248 hits to
40,820. Turning bulges on adds a pass over the genome for each bulge size. Start
with the defaults. You can always press **Stop search**.

**Something else**
Copy the text from the black window and from the app's run log, and send both to
Yao — those two together say what happened.

---

## Adding gene names (optional)

With a gene annotation file, every hit is labelled with the gene it lands in and
whether it is exonic, intronic or intergenic.

1. Download <https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/genes/hg38.ncbiRefSeq.gtf.gz>
   (40 MB).
2. The file ends in `.gz`, which Windows cannot open on its own, and the tool
   needs it unpacked. Install **7-Zip** from <https://www.7-zip.org/> (free),
   then right-click the file → **7-Zip → Extract Here**. You get
   `hg38.ncbiRefSeq.gtf`, about 1.5 GB. Put it in the project's `genomes`
   folder, next to the genome file.
3. In the app, put that path in the **Gene annotation GTF** box, e.g.
   `C:\Users\you\Documents\cas-offinder-user-friendly\genomes\hg38.ncbiRefSeq.gtf`

The first search after starting the app is then about a minute slower, because
the file is read once and remembered.

## Getting updates later

When the tool is improved, pick up the new version by opening a Command Prompt
and typing:

```
cd %USERPROFILE%\Documents\cas-offinder-user-friendly
git pull
```

Your genome paths and your downloaded genome are untouched. `cas-offinder.exe`
stays where it is too.

## What is in this folder

| file or folder | what it is |
|---|---|
| `README.md` | this guide |
| `1-SETUP.bat` | step 4: downloads the search engine, checks your computer |
| `2-GET-GENOME.bat` | step 5: downloads a genome and tells the app where it is |
| `3-START-APP.bat` | step 6: starts the tool — the one you use every day |
| `WHATS-MISSING.bat` | the check to run when something does not work |
| `offinder-web\` | the app itself, and its own README describing every feature |
| `cas-offinder.exe` | the search engine — `1-SETUP.bat` puts it here |
| `genomes\` | where `2-GET-GENOME.bat` puts the genome |

`first-run.py`, `get-genome.py`, `start-app.py` and `check-setup.py` are what
those `.bat` files run; you never need to call them yourself, but you can read
them — they are short.

A full description of what the tool can do — scores, bulges, the alignment view,
exports — is in [offinder-web/README.md](offinder-web/README.md).
