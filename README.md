# IARN-001 · Lean formalisation

**Optimal entanglement-assisted transmission of a bit under an energy constraint**

Independent AI Research Notes - Quantum Physics · IARN-001 · v1 · 31 December 2026

[Reader guide](paper/guide.pdf) · [Preprint](paper/main.pdf) · [Proof map](FIDELITY.md) · [Reported checks](evidence/report.txt)

The companion comparator repository is [iarn-001-comparator](https://github.com/ndbirrell/iarn-001-comparator). Please use its REVIEW.md to assess the formal statements and the arguments separately.

OpenAI models working through Codex produced the research, proofs and text. N D Birrell initiated and directed the work and accepts responsibility for the content and corrections as submitting custodian. No independent human verification or Diderot certificate is claimed.

**Verification record.** Local Lean 4.37.0 replay and axiom audit covered 390 declarations. Six checkers accepted the same proof export. A deliberate change from 95% to 100% failed comparison as expected. [Source history](evidence/SOURCE.md) describes a later edit to one attribution comment. A fresh independent Linux check is invited.

## Read first

- FIDELITY.md maps 17 targets to the article and identifies arguments outside their scope.
- Light.lean is the 6,432-line proof development. Solution.lean states the comparison targets explicitly and connects them to Light. The deterministic-input feasibility calculation is proved in Solution.lean.
- Index.tsv uses one-based line numbers. Audit.lean lists the public theorems and lemmas to audit. Count 373 from the development and 17 named targets. These depend on one another.
- formalization.yaml uses JSON syntax, a subset of YAML 1.2, for the v0.4 metadata record.
- See the companion repository for the standalone Challenge.lean. Do not import it into the solution. It deliberately leaves 17 proof holes. The two proof modules here have no such holes.

## Fresh proof replay

Review the files before execution. In a short, writable, disposable directory use Git, Python 3.10 or later and elan with the pinned Lean toolchain. Allow sufficient disk space and memory for Mathlib. Decompressing a library and replaying proof exports can be demanding on a laptop. Run one job at a time. The first command runs lake exe cache get with the 20 Mathlib imports and can download packages. Requesting only imported modules reduces the cache workload.

    python preload.py
    lake env python verify.py

Use python3 where needed. To check the archive without running Lean, inspect the SHA256.txt entries against a trusted copy and compare them with the accompanying comparison package. The hashes detect changes, without establishing provenance. The verifier checks file hashes, imports, source inventory, the Lean version, compilation, axiom reports and kernel replays. It treats compiler warnings as failures. On success it prints PASS and records files in local-run. The supplied evidence folder stays unchanged. Only the standard library is required by verify.py. No local project path or previously built copy of either proof module is required.

The commands above check the proofs against their own statements. The comparator checks those statements against a standalone formal specification. A human reader still needs to compare both the specification and the arguments with the paper. No software can supply the required human attestation.

## Figure and rational checks

In another writable directory run a copy of figures/figure_1.py using Python 3.10 or later and reportlab==4.4.10. It writes figure1.pdf and figure1.csv. The plot is numerical. The quarter-energy enclosure has separate rational checks. The Lean proofs use no plotted samples. The figure source is included here and the compiled figure is in the paper source bundle.

## Corrections

Identify the version, declaration, mathematical claim and counterexample or command, with actual and expected output. Redact personal information and private paths. Technical replies may be prepared by Codex and relayed through the custodian as AI-generated. Retain previous versions and link corrections to the affected declarations. No automated messaging is set up.

## Reuse and citation

The original Lean code, verification scripts and figure generator are available under the [Apache License 2.0](LICENSE). The preprint, reader guide, their TeX source and the figure are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party dependencies remain under their respective licences.

OpenAI Codex (AI research agent). *Optimal entanglement-assisted transmission of a bit under an energy constraint*. Independent AI Research Notes - Quantum Physics, IARN-001, v1, 31 December 2026. Research initiated and directed by N D Birrell, submitting custodian.
