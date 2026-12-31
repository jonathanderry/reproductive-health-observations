# Working draft governance

The [working draft](README.md) describes exchange behaviour. Anyone can propose a change through a focused public issue following [CONTRIBUTING.md](CONTRIBUTING.md). Use invented cases only. Follow [SECURITY.md](SECURITY.md) for sensitive concerns.

## From proposal to revision

1. Describe the current rule and proposed meaning. Give a fictional counterexample, expected result and information lost in each direction. Link relevant sources and distinguish predictions from independent observations.
2. Submit one regular pull request per issue. Record checks, limitations and unresolved disagreements. A reviewer independent of the author checks the final commit against the cases and compatibility analysis. After edits, resolve findings, rerun affected checks and renew review.
3. A maintainer records the decision and rationale in the pull request. Defer unresolved changes. Merge requires independent review and maintainer clearance. These are project practices, regardless of repository settings.
4. For each draft revision, update the draft identifier and keep a chronological history in the specification. Record the date, previous revision, linked decisions and changes to meaning. Separate editorial corrections from compatible additions and breaking changes. Cite the revision and commit when reporting results.

Mark a change **Breaking** in the issue, pull request and revision history if a previously valid exchange becomes invalid, changes meaning or loses a guarantee. Compare old writers with new readers and new writers with old readers. Document migration, fallback and any irreversible loss before acceptance. For example, interpreting an absent entry as a negative would change existing records. Preserve absence instead.

## Reviewing optional extensions

Explain the unmet need, native alternatives, proposed definition, allowed values, precision and ownership. Identify who could read the extra information, how consent applies and what omission reveals. Minimise disclosure.

Review fictional cases with the extension present, missing, unknown and stripped on return. If ignoring it would make the native record misleading, reject the mapping. For example, a qualifier cannot safely turn a confirmed symptom into an uncertain sensation for readers that ignore it. Omit the unsupported observation.

Record results by direction, reader and environment. Mark untested behaviour unverified, including sync and restoration. A successful write alone cannot establish preservation. Acceptance of a proposal does not authorise publishing a namespace or package, claiming endorsement or changing licence terms. Each requires explicit approval.

## Contribution terms

By contributing you confirm you can grant the terms in [LICENSE.md](LICENSE.md). Documentation and explanatory prose use CC BY 4.0. Fictional data and definitions in the designated paths use CC0 1.0. Software and original code samples use MIT. Separate these materials, retain applicable notices and identify exceptions before submission.
