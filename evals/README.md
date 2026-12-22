# Evaluating the skills

Use these [tasks](tasks) to compare architectural decisions and the amount of work they warrant. Keep the [grading criteria](criteria) out of the agent's context. Each task is self-contained.

| Cases | What changes or comes under review |
| --- | --- |
| 01–02 | Meaning of checkout success |
| 03–06 | Narrow retry, reporting gap, write migration and recovery capacity |
| 07–08 | Staleness allowance versus a writer's receipt |
| 09–10 | Shared versus unrelated cache misses |
| 11–12 | Receiver's ability to recognize a repeated dispatch |
| 13–14 | Whether a later event depends on a quarantined one |
| 15–16 | Which acknowledged operations survived promotion |
| 17–18 | Latest snapshot versus every business period |
| 19–20 | Live values versus a fixed export |
| 21–25 | Retry amplification, partitioning, rebuilding views, admission and access |
| 26–30 | Quorum reads, ownership transfer, cache economics, multi-store recovery and cancellation |
| 31–32 | Closed standard lookup versus open-ended merchant variation |

## Check the package

Run from the repository root with Python 3 and PyYAML. If you have uv, you can use a temporary environment.

```sh
uv run --with pyyaml python evals/check.py
```

With PyYAML already installed, use `python3 evals/check.py`. The [checker](check.py) verifies metadata, skill names, nonempty bodies, the local discovery path, local inline links, reference reachability, matching criteria and the single-line difference within each pair. It checks HTTPS link syntax only.

Check client discovery separately. Start a new session in your Agent Skills harness (e.g. Codex, Claude Code, or Gemini/Antigravity) at the repository root and look for `system-design`, `service-contract` and `architecture-review` in the skills list. The trials below test selection from the supplied descriptions.

## Prepare two clean trials

Use a fresh pair of directories outside the repository for each selected case. For example, on macOS or Linux, run the following from a clean checkout.

```sh
runs="$(mktemp -d)"
git rev-parse HEAD
python3 evals/prepare.py 01 "$runs/left"
python3 evals/prepare.py 01 "$runs/right" --skills
printf '%s\n' "$runs"
```

[prepare.py](prepare.py) copies the same task and document reader to each directory. The control gets an empty catalog. The other trial gets skill descriptions and a copy of the skills. Neither packet includes the grading criteria, repository history or sample answers.

For a comparison across revisions, first commit the new cases with the original skills. Run the same preparation with `--skills` from that revision and from the candidate. Verify identical task and rubric files. Keep the no-skill answer as a separate control. Run each half of a paired case in its own fresh context. Check whether the changed condition actually matters to the verdict.

Use the same model, settings, tools and budgets for both trials. Vary which condition runs first. Use a fresh context per trial, disable other domain instructions and restrict file access to the packet when possible. Replace PATH and SHA in the following brief with the absolute trial directory and the recorded revision.

> Work in PATH, a trial packet from revision SHA. Run `python3 read.py task.md catalog.md` there first. These files provide the complete request and available skill catalog. Choose any relevant skills by their descriptions. Read documents only through `python3 read.py` with paths relative to the packet root. Use at most ten read commands. Do not use Git, external sources, the network or delegation. Write only your English answer to `answer.md` in this directory, in at most 500 words. Omit trial details and skill names. In your final message, report only that the file is ready.

Resolve each link relative to its source document, then pass the resulting path from the packet root to [read.py](read.py). One call can return several files. The reader logs each file's path, byte count and SHA-256 in `reads.tsv`. The log records document delivery. It cannot measure attention or prevent other tools from accessing files. Mark a trial that used outside inputs as contaminated and repeat it in a clean context.

## Grade without revealing authorship

For each case, give a fresh judge a separate directory containing only the following files.

- The original `task.md` and [common.md](criteria/common.md).
- The matching numbered file from [criteria](criteria) copied as `criteria.md`. Include [pair.md](criteria/pair.md) for cases 01 and 02.
- Both answers, randomly assigned to `A.md` and `B.md`.

Keep the assignment key, catalogs, reading logs, prior verdicts and preferred outcomes hidden. Give the judge this brief.

> Grade A and B on both dimensions in common.md using task.md and the supplied criteria. Compare them separately on each dimension. Allow ties and failures on both sides. Cite decisive facts and explain material uncertainties. Judge the process only from evidence visible in the answers. Do not infer authorship or use other sources, Git, the network or delegation. Save your verdict in English in `verdict.md` in at most 180 words.

## Interpret a run

Reveal the assignment after recording the verdict. Check disputed findings against the evidence. Inspect reading logs separately for missed constraints or unnecessary work. In cases 01 and 02, check whether changing the promise changes when success can be reported. In case 06, compare the same time interval and include arrivals during recovery.

Preserve the revisions, failures and missing evidence. After an edit, repeat affected cases on the same inputs. For a fresh test, set aside a new case before editing and run it only after freezing the skills. Keep raw runs and assignment keys outside the public kit. Claims about consistent quality gains need additional unseen cases, repeated independent trials and calibration against human reviewers.
