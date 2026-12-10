# Installing a LaTeX environment (Windows / Linux / macOS)

This skill's output is a `.tex` that **must compile** — compile verification is a mandatory step, not an option. This file gives three-platform guidance for installing the LaTeX toolchain. Detect first, then install whatever is missing.

## 0. Detect the existing environment first

```bash
which latexmk pdflatex xelatex bibtex 2>/dev/null
latexmk --version 2>/dev/null && echo "latexmk ready"
pdflatex --version 2>/dev/null | head -1
xelatex --version 2>/dev/null | head -1
```

- `latexmk` found → the toolchain is ready; go straight to `latexmk -pdf main.tex` (English) / `latexmk -xelatex main.tex` (Chinese).
- Only `pdflatex`/`xelatex`, no `latexmk` → install `latexmk` (see each platform).
- Nothing found → install a full distribution for your platform below.

> Windows users: Claude Code's `Bash` tool on Windows usually routes through Git Bash or WSL. The Windows section below gives two paths (MiKTeX + Git Bash / WSL + TeX Live); **WSL has the best compatibility** (identical to Linux).

## 1. Linux

### Debian / Ubuntu (most common)

```bash
# Lean but sufficient (what this skill's article template needs + common journal packages)
sudo apt update
sudo apt install \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-fonts-extra \
  texlive-science texlive-bibtex-extra \
  latexmk

# Or install everything in one go (~5 GB, worry-free, almost never missing a package again)
sudo apt install texlive-full latexmk
```

### Fedora / RHEL

```bash
sudo dnf install texlive-scheme-full latexmk
```

### Arch / Manjaro

```bash
# Package names may shift between releases; the Arch Wiki is authoritative
sudo pacman -S texlive-meta biber latexmk
```

### Generic installer (any distribution, installs into /usr/local/texlive)

Use the official installer when the distro's TeX Live is too old:

```bash
cd /tmp
wget https://mirror.ctan.org/systems/texlive/tlnet/install-tl-unx.tar.gz
tar -xzf install-tl-unx.tar.gz && cd install-tl-2*
sudo ./install-tl            # interactive; add --no-interaction to install the default set
# Afterwards add /usr/local/texlive/2024/bin/x86_64-linux to PATH
```

Verify:
```bash
latexmk --version
pdflatex --version
```

## 2. macOS

Homebrew is required first (see https://brew.sh if missing).

### MacTeX (complete, recommended, ~4 GB, includes latexmk and nearly all packages)

```bash
brew install --cask mactex
```

After installation MacTeX lives in `/Library/TeX/texbin`, and the brew cask adds it to PATH via `/etc/paths.d/` automatically; **open a fresh terminal** or run `eval "$(/usr/libexec/path_helper)"` for it to take effect.

### BasicTeX (lean, ~100 MB, add packages as needed)

```bash
brew install --cask basictex
eval "$(/usr/libexec/path_helper)"
sudo tlmgr update --self
# Add what this skill needs + common packages
sudo tlmgr install latexmk \
  collection-latexextra collection-fontsrecommended \
  collection-mathscience collection-langchinese
```

Verify:
```bash
latexmk --version
```

## 3. Windows

### Option A: WSL + TeX Live (recommended — identical to Linux, best compatibility)

Install per the Linux section above inside WSL (Ubuntu). If Claude Code's `Bash` tool runs through WSL, `latexmk` is directly available.

```powershell
# Install WSL from PowerShell (if not already installed)
wsl --install -d Ubuntu
```
Then enter WSL and run `apt install ...` as in the "Debian / Ubuntu" section.

### Option B: MiKTeX (native Windows, lightweight, installs packages on demand)

```powershell
# winget (bundled with Windows 10+)
winget install MiKTeX.MiKTeX
# or chocolatey
choco install miktex
```

After installation:
1. Open **MiKTeX Console** → Settings → set "Install missing packages on-the-fly" to **Yes** (packages download automatically during compilation, saving you manual installation).
2. Install `latexmk`: MiKTeX Console → Packages, search `latexmk` and install it; or on the command line, `mpm --install=latexmk`.
3. Confirm PATH contains the MiKTeX bin directory (default `%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64`) — ticking the "add to PATH" option during installation usually takes care of this.

### Option C: TeX Live (native Windows, complete, consistent with Linux/macOS)

```powershell
winget install TeXLive.TeXLive
# or download the full installer / ISO from https://tug.org/texlive/acquire.html
```
Default PATH is `C:\texlive\2024\bin\windows`. Includes `latexmk`.

### Verify on Windows (PowerShell or Git Bash)

```powershell
latexmk --version
pdflatex --version
xelatex --version
```

> Git Bash users: once the MiKTeX / TeX Live bin directory is on the system PATH, `latexmk` works directly in Git Bash.

## 4. Handling missing packages

When compilation reports `! LaTeX Error: File 'xxx.sty' not found`:

| Distribution | Install command |
|--------|----------|
| TeX Live (Linux generic installer) / MacTeX / BasicTeX | `sudo tlmgr install <package>` (the package name is usually the `.sty` name without extension, e.g. `tlmgr install booktabs`) |
| MiKTeX | Enable on-the-fly installation; or `mpm --install=<package>`; or search and install in MiKTeX Console → Packages |
| Debian/Ubuntu texlive-* | Install the corresponding collection: `sudo apt install texlive-latex-extra texlive-science texlive-fonts-extra` |
| Fedora | `sudo dnf install 'tex(<package>.sty)'` or install `texlive-scheme-full` |

## 5. Packages this skill commonly needs

The packages used by the default `article.tex` skeleton — installing these covers the vast majority of English manuscripts:

```
amsmath  amssymb  amsthm  mathtools     # math
graphicx  booktabs  caption  subcaption  float   # figures and tables
listings                                  # code
natbib                                    # bibliography (authoryear style)
xurl  hyperref                            # links (hyperref loads last)
```

**Chinese manuscripts** additionally need `xeCJK`: in TeX Live / MacTeX it belongs to `collection-langchinese` (`sudo tlmgr install collection-langchinese`), or `texlive-lang-chinese` on apt; MiKTeX fetches it automatically with on-the-fly installation. Compile with `xelatex`, and a Chinese font must be installed on the system (`Noto Serif/Sans CJK SC` etc.; check available fonts with `fc-list :lang=zh`).

## 6. Verify the installation by building the template

```bash
cd outputs/lucas-paper-latex/<slug>/
latexmk -pdf main.tex        # English manuscript; a generated main.pdf means ready
latexmk -xelatex main.tex    # Chinese manuscript (needs xeCJK + a Chinese font)
latexmk -c main.tex          # clean auxiliary files (.aux .log .fls ...)
```

If `main.pdf` is produced and the end of the `.log` shows no `! `-level errors, the toolchain is ready. Common warnings (e.g. `Overfull \hbox`) do not block compilation; tune them as needed.
