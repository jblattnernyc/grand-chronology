# Grand Chronology software versioning standardization

**Closeout date:** December 4, 2026  
**Assessment work:** COMPLETE  
**Closeout disposition:** John Blattner accepted this closeout on December 4, 2026 and authorized one archival move to `GC ARCHIVE/GC 2026/GC SOFTWARE VERSIONING STANDARDIZATION - 2026-12-04`. Git publication of the accession requires a separate decision.

## Outcome and continuing authority

The project examined how Grand Chronology applications acquired their version numbers and how OpenAI model transitions affected Runner and Verifier. On December 4, 2026, John Blattner adopted independent, prospective `MAJOR.MINOR.PATCH` numbering for the official Runner and Verifier, starting from Runner `3.5.0` and Verifier `3.0.1`. Each future increment requires a rationale in the affected application’s changelog, including the reason and compatibility consequences of an owner-designated exception.

**The continuing authority is the “Runner and Verifier release versioning” section of the repository-root `GC_GUIDELINES.md`.** The two component instruction files refer maintainers to that section. Public commit `56a64394bdcaec9678745fc73e8ea66688c32dd1` published those three policy documents. The assessments and this closeout were prepared in the untracked project workspace. [Public policy commit](https://github.com/jblattnernyc/grand-chronology/commit/56a64394bdcaec9678745fc73e8ea66688c32dd1) · [Continuing canonical guidelines](https://github.com/jblattnernyc/grand-chronology/blob/main/GC_GUIDELINES.md#runner-and-verifier-release-versioning)

## Assessment inventory

| Assessment | Bytes | SHA-256 |
|---|---:|---|
| [Grand Chronology Application Versioning Assessment.md](<Grand Chronology Application Versioning Assessment.md>) | 49,332 | `ab4fb3868bf8c4de068362ddae09529ffadc80ad90e599f1752daba1f6dd691d` |
| [OpenAI Model Transitions and Version Decisions for Runner and Verifier.md](<OpenAI Model Transitions and Version Decisions for Runner and Verifier.md>) | 52,975 | `182e0e22be98575cff678baa99a60c97c5a28753b9c3a879d7872f607564fb3b` |

**Application versioning assessment.** Preserves the component release histories, the distinction between proposed and accepted versions, and the evidence behind the adopted numbering convention. Some early version families were assigned retrospectively. Where a source records the change and number but omits the reason for the increment, the assessment identifies the explanation as an interpretation. Recommendations for other applications remain advisory.

**Model-transition assessment.** Preserves the reasoning behind independent release decisions for Runner’s prompt generation and Verifier’s export parsing. Its census describes a dated index snapshot of 524 physical files that includes drafts, tests, and supplementary records. Public availability, a model label in a transcript, and a tested application capability establish different facts. The evidence cannot identify every historical backend or the first-ever use of each model.

## Validation and preservation purpose

Closeout validation checked the two filenames, byte counts, and SHA-256 digests against the files on disk. Both owner-decision notes agree with the canonical rule on date, scope, and baselines. The cited commit contains exactly the canonical guidelines and the Runner and Verifier instruction files. The workspace inventory consists of the two assessment files above and this closeout record, all regular Markdown files.

Preserving the three documents together would retain the research and decision rationale behind the published rule. The commit preserves the policy text. The workspace supplies the historical comparisons, rejected alternatives, and evidentiary limits that explain it. Repository-relative citations inside the assessments reflect their original workspace location.
