# Off-target finder — setup guide for Windows

This is a tool for finding CRISPR off-target sites. You type a guide sequence,
it searches a whole genome, and it shows you the sites that could be cut, with
scores, gene names, charts and a report you can save.

Everything runs on your own computer. Nothing is uploaded anywhere, and the tool
works without an internet connection once it is set up.

**You do not need Linux, WSL, or any knowledge of the command line.** It all runs
on ordinary Windows. This was tested end to end on a stock Windows 11 laptop:
Windows 11, Intel graphics, nothing special installed.

You will type a few commands, but every one of them is written out below for you
to copy. You do not need to understand them.

**Time needed:** about 20 minutes of your attention, plus a long download (the
human genome is 800 MB) that you can leave running.

---

## What you are installing, and why

| Thing | Why you need it |
|---|---|
| **Python** | The tool is written in Python. Python is the program that runs it. |
| **Git** | How you get a copy of this project onto your computer, and how you get updates later. |
| **cas-offinder.exe** | The actual search engine. It does the heavy work of scanning the genome. One small file. |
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

## Step 4 — Get the search engine (cas-offinder.exe)

This is the program that does the actual searching. It is a single file, and it
is published by the people who wrote Cas-OFFinder.

1. Go to <https://github.com/snugel/cas-offinder/releases/tag/2.4.1>
2. Under **Assets**, click **cas-offinder_windows_x86-64.zip** to download it
   (about 190 KB — it is small).
3. In File Explorer, find the downloaded zip in your Downloads folder,
   **right-click it → Extract All… → Extract**.
4. Inside you will find one file: **cas-offinder.exe**. Copy it (Ctrl+C) and
   paste it (Ctrl+V) into your project folder
   `Documents\cas-offinder-user-friendly` — the folder that contains the
   `offinder-web` folder.

That is all. The app looks for `cas-offinder.exe` in that folder by itself; you
do not have to tell it where the file is.

> Windows may warn you about running a downloaded program the first time. It is
> the official release from the Cas-OFFinder project
> (<https://github.com/snugel/cas-offinder>), published in 2021 and unchanged
> since.

## Step 5 — Download a genome

The tool searches real DNA, so you need the DNA of the species you work on. One
file is enough, and you only ever download it once.

**Human (GRCh38 / hg38)** — click this link and the download starts:

> <https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/hg38.2bit>
>
> **797 MB.** Expect 5–30 minutes depending on your connection.

**Mouse (GRCm39 / mm39)**, if you work on mouse:

> <https://hgdownload.soe.ucsc.edu/goldenPath/mm39/bigZips/mm39.2bit>
>
> **780 MB.**

These come from UCSC, the standard public source for genome sequence.

When it finishes:

1. Make a folder for it — in File Explorer, go to `C:\`, right-click →
   **New → Folder**, and name it `genomes`. (Anywhere works; `C:\genomes` is
   just short and easy to type.)
2. Move `hg38.2bit` into it, so the file sits at `C:\genomes\hg38.2bit`.

Do **not** unzip or rename it. `.2bit` is the format the tool reads directly.

> **Check the size when it is done.** A half-finished download is the most common
> cause of strange errors later. Right-click the file → **Properties**: it should
> say about 760 MB (which is how Windows writes 797 million bytes). If it is much
> smaller, delete it and download again.

## Step 6 — Check that everything is in place

Back in the Command Prompt window (the one that is inside the project folder),
type:

```
python check-setup.py
```

This looks around your computer and prints a line for each thing: `OK` for what
is ready, `MISSING` for what is not, with what to do about it. It changes
nothing.

Fix anything it reports as `MISSING`, then run it again. When it says
"Everything needed is in place", carry on.

*(If you prefer clicking to typing: double-click **check-setup.bat** in the
project folder instead. It does the same thing.)*

## Step 7 — Start the app

Type:

```
cd offinder-web
python server.py
```

Two things happen: the black window prints

```
Cas-OFFinder web app running at http://127.0.0.1:8765
Press Ctrl+C to stop.
```

and your browser opens the app by itself. If it does not, open your browser and
go to **<http://127.0.0.1:8765>**.

*(Clicking instead of typing: double-click **start-app.bat** in the project
folder.)*

Two things to know about that black window:

* **Leave it open.** It *is* the app. Closing it stops the app, and the page in
  your browser stops working.
* To stop the app when you are done, click the black window and press
  **Ctrl+C**, or just close it.

Nothing is published to the internet by this. `127.0.0.1` means "this computer";
nobody else can reach it.

## Step 8 — Tell the app where the genome is

In the app, the left-hand column starts with **Genome**.

1. In the dropdown, choose **Human (GRCh38/hg38)**.
2. In the box labelled **Path to FASTA folder or .2bit file**, type:
   `C:\genomes\hg38.2bit`
3. Click outside the box. The small dot next to the dropdown turns **green**
   when the file is found. Red means the path is wrong — check for typos, and
   check the file name in File Explorer.

This is saved, so you only do it once.

**Gene annotation (optional, skip it the first time.)** If you also want each
hit labelled with the gene it falls in, see
[Adding gene names](#adding-gene-names-optional) at the end.

## Step 9 — Run your first search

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

You are done. From now on, starting the tool is just: double-click
**start-app.bat**.

---

## If something goes wrong

Run `python check-setup.py` first — it catches most of these by itself. The rest,
in the order people actually hit them:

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
`cas-offinder.exe` is not in the project folder. Re-do Step 4, and check it is in
`Documents\cas-offinder-user-friendly\`, next to the `offinder-web` folder — not
still inside the zip, and not inside `offinder-web`.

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
genome — it will look like it has hung. Fix Step 4.

**A missing `VCRUNTIME140.dll` or `MSVCP140.dll`**
A Windows support library that some machines lack. Install it from
<https://aka.ms/vs/17/release/vc_redist.x64.exe>, then try again.

**"Genome path does not exist"**
The path in the Genome box does not match the file. In File Explorer, open the
folder, click once on the file, then click the address bar to see the full path,
and make sure the box matches it exactly — including `.2bit` at the end.

**The page says the genome dot is green but the search finds nothing at all**
Check the guide sequence is the protospacer **without** the PAM, and that all
guides in the box are the same length. The tool requires equal-length guides.

**The browser shows "can't reach this page"**
The app is not running. Look for the black window; if it is gone, start the app
again (Step 7).

**The page loads but looks wrong, or shows results you did not ask for**
Something else on your computer is already using the same address — this happens
if you have another copy of the tool running, including one inside WSL. Stop the
other copy, or start this one on a different address: in the black window type
`set PORT=8766` then `python server.py`, and open <http://127.0.0.1:8766>.

**"Address already in use" when starting the app**
The app is already running in another window. Open
<http://127.0.0.1:8765> instead of starting a second copy.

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
   `hg38.ncbiRefSeq.gtf`, about 1.5 GB. Put it in `C:\genomes` next to the
   genome.
3. In the app, put that path in the **Gene annotation GTF** box:
   `C:\genomes\hg38.ncbiRefSeq.gtf`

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
| `check-setup.py` | the check in Step 6: reports what is ready and what is missing |
| `check-setup.bat` | double-click version of the same check |
| `start-app.bat` | double-click version of "start the app" |
| `offinder-web\` | the app itself, and its own README describing every feature |
| `cas-offinder.exe` | the search engine — you add this yourself in Step 4 |

A full description of what the tool can do — scores, bulges, the alignment view,
exports — is in [offinder-web/README.md](offinder-web/README.md).
