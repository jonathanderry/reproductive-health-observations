# Fictional transfer cases

Revision 1 adds ten proposed expectations under the [repository terms](../LICENSE.md). The [case data](cases.json) is original CC0 1.0 material. The first five cases follow the [worked examples](../examples/cases.md) in order. All use the [draft meanings](../README.md).

Each case starts with an empty destination. Select only the observation details in `input`. Writer and reader zones describe the test environment. The hypothetical `target` sets the available capabilities. Compare the forward result with `answer` and `outcome`, disclose each `loss` before transfer, then compare a fresh read of the destination alone with `reverse`. An unsupported case leaves the destination empty and the original intact.

These are harness prompts, independent of any exchange format. IDs identify cases only. Existing readers can ignore this directory. Actual transfer behaviour remains unverified in both directions.

## Revision 2 — offline checks

From the repository root with Python 3.9+ and its standard library, run

```sh
python3 -B -m unittest discover -s checks
python3 -B checks/validate.py
```

The validator expects a nonempty array of cases with distinct IDs after trimming whitespace. Each case needs nonblank text for `id`, `input`, `target`, `answer` and `reverse`. Under the [draft fidelity rules](../specification/core.md), `exact` requires an empty `loss` array. Both `partial` and `unsupported` require at least one nonblank description and no blank entries. Extra fields are ignored.

The checker also looks for existing paths inside the repository in simple single-line Markdown links and reference definitions. It skips external URLs and fragments. It does not parse full Markdown syntax or check headings.

These checks cover corpus consistency only. Reviewers still need to judge whether the named losses are complete and the forward and reverse expectations make sense. Implementation compliance requires separate evidence. This revision leaves the fictional data and exchange meanings unchanged.
