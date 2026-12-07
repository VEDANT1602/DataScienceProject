# Running the November collection

## Run all six

From the repository root, use Python 3.11 in a virtual environment. The root requirements record the tested dependency versions; each project also has a narrower standalone setup.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python scripts/verify.py
python scripts/reproduce.py
```

The last command reproduces five local experiments and a tiny original recommendation fixture. Fresh outputs go to ignored `runs/reproduction/`; the committed results stay available for comparison. To reproduce the real MovieLens run, first read the [data terms](../projects/temporal-recommendations/DATA_CARD.md), then run `python scripts/reproduce.py --include-public-data`.

[The recorded verification](../reports/verification.json) identifies the executed tests and environment. The GitHub workflow runs contract tests; it does not claim to rerun the full public-data benchmark.

## Earlier projects revisited on November 19

For FormVision, the February 2025 commit already contains the pose notebooks and videos. The November update points from the rep-counting rules to the annotated clip. [Original implementation](https://github.com/VEDANT1602/FormVision/commit/6cca5261bcc026f2716690c66a53c3795b59cc8b) · [Documentation update](https://github.com/VEDANT1602/FormVision/commit/1ae9e609ea4f5bf83911884018f87f0534ad02f2)

The spoken-digit classifier also dates to 2025. The November revision repaired the audio entry points and added a fresh evaluation on the supplied recording split. [August source](https://github.com/VEDANT1602/spoken-digit-classifier/commit/f232c8b94efc8985df87815f4051f8097dd62ac8) · [November revision and run record](https://github.com/VEDANT1602/spoken-digit-classifier/commit/7731e9c853431055c570c727b9308d4ab76c1462)
