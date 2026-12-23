# Pitch Selection and Contact Quality: 2026 Milwaukee Brewers
Luis Gomez | BUAN 314-370 | Python + VS Code

**Status: runnable code template, NOT a completed research submission.** No authentic 2026 pitch data were available in the supplied materials, so results and conclusions have NOT been fabricated. This package runs after Statcast data are obtained. The static PDF must be compiled in Overleaf, the final report interpretation must be written by Luis, and a recording must be made by Luis.

## Run in VS Code (terminal)
1. Open this extracted folder in VS Code.
2. `python -m venv .venv` and activate it (Windows: `.venv\Scripts\activate`; macOS: `source .venv/bin/activate`).
3. `python -m pip install -r requirements.txt`
4. Download a Brewers Statcast CSV into `data/raw/statcast_2026.csv` from Baseball Savant **or** run `python scripts/01_download.py` (requires internet; verify terms).
5. `python run_all.py` (downloads only if raw file is missing; creates outputs, graphics, an offline HTML preview and a LaTeX report source).

## Design notes
One row is a pitch thrown by a Milwaukee pitcher in a **regular-season** game. All pitches are used for pitch-mix calculations; contact analyses use rows with `type == X` and recorded `launch_speed`. Hits and home runs are defined using `events`; this may exclude nonterminal balls in play for which a final plate appearance outcome is not attached to that pitch, and therefore must be audited.

**Important methodological limitation:** 'predict at release' cannot conventionally use the observed `plate_x` or `plate_z` as features, since these describe where the ball crosses the plate rather than information certain at release. Models below use `pitch_type`, `release_speed`, `balls`, `strikes`, `runners_on`; they do NOT use those observed plate locations. Also the hit model is conditional on a batted-ball event with exit velocity measured. Results cannot be interpreted as unconditional hit risk per pitch or as causal evidence that changing pitch selection will reduce hits.

This course uses *only* ordinary least squares, including an OLS linear probability model. There is no test-train split, per course instructions. Both fits are in-sample.

## Script table
| Script | Reads | Writes |
|---|---|---|
| 01_download.py | MLB Statcast via pybaseball | raw CSV |
| 02_analyze.py | raw CSV | processed CSV, summary tables, figures, audit/codebook, model tables |
| 03_publish.py | output tables | single offline HTML file, LaTeX source |
| run_all.py | coordinates scripts | rebuilds analysis |

## References
- https://baseballsavant.mlb.com/statcast_search
- https://baseballsavant.mlb.com/csv-docs
- https://github.com/jldbc/pybaseball

## Must be completed by the student
- Rewrite three statements in your own words and finalize the prospectus in documentation/proposal.md.
- Read the audit, approve cleaning decisions; check license, privacy and provenance.
- Fill expectations and first-person interpretations based on **actual** output.
- Verify correlation viability (absolute correlation about 0.2 with at least one valid feature for EACH target).
- Add report prose and recommendations in your own words; compile `report/static/main.tex` in Overleaf.
- Create and record a 18-22 minute presentation with your camera, postmortem and slide PDF.
- Publish a GitHub repository with commits across the project, and HTML on GitHub Pages; run fresh-clone test.

AI disclosure draft: Microsoft 365 Copilot assisted with the initial Python project structure and code. The student must document subsequent prompts, data validation, corrections, and interpretation.
