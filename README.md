# Murloc game project
Status: work in progress.\
No AI-generated code: every line of code here is written by me.

A console game about a murloc named MrGlMrGl.
It is a fan project. 
It is not affiliated with Blizzard and does not contain any Blizzard files.

## Links to design files:

[Game design](game_design.md)
[Visual design](visual_design.md)

## How to run

You need git and Python 3.14.

On RHEL/CentOS/Fedora, install Python 3.14 with:

```bash
sudo dnf install python3.14
```

On other systems, install Python 3.14 first.

Clone the repository and start the game:

```bash
git clone https://github.com/kmahda/murloc.git
cd murloc
python3.14 murloc.py
```

## How to run the tests

Run this from the `murloc` directory:

```bash
./run_tests.sh
```

```pytest
python -m pytest
```

Each test prints `PASS` or `FAIL`. If a test fails, you also see the difference between the expected and the real output.
