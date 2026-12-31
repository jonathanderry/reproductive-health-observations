# Draft 0.1 release notes and interoperability review

Editorial revision 1 · 2026-12-31 · [Issue #7](https://github.com/jonathanderry/reproductive-health-observations/issues/7) · Reviewed baseline `4dfc192`

Working draft only. No release, certification or independent platform results. All directions below remain **unverified** in software.

## Changes since the initial 0.1 text

- [Meaning and loss](https://github.com/jonathanderry/reproductive-health-observations/pull/8) separates fidelity from evidence and explains time, conflicting claims and repeat delivery.
- [Fictional cases](https://github.com/jonathanderry/reproductive-health-observations/pull/9) and [offline validation](https://github.com/jonathanderry/reproductive-health-observations/pull/13) add reproducible review inputs and structural checks.
- [HealthKit boundaries](https://github.com/jonathanderry/reproductive-health-observations/pull/11) describe proposed iOS reads and writes. [Symptom detail review](https://github.com/jonathanderry/reproductive-health-observations/pull/12) defers both extensions.
- [Governance](https://github.com/jonathanderry/reproductive-health-observations/pull/10) adds review and sensitive reporting procedures.

This index adds no exchange fields or breaking changes. Old and new readers use the same native answers. Writers need no migration. A reader cannot recover discarded details by upgrading.

## Directional loss matrix

Read each [fictional input](fixtures/cases.json) against its stated target only. The return column uses the destination alone, with a reader able to retain the surviving facts. Disclose partial losses before transfer. Omit unsupported observations and keep originals in the authorised journal.

| Case | Forward fidelity and destination | What comes back |
|---|---|---|
| headache-blank-day | Exact · Monday no, Tuesday blank | One answered day, zero affected. Tuesday stays unknown. |
| night-sweat-count | Partial · Wednesday affected, count lost | One affected day. Neither one nor two episodes can be inferred. |
| possible-warmth | Unsupported · omit the uncertain sensation | No answer about hot flashes, including absence. |
| mixed-mood-scopes | Exact · one pleasant day and two anxious moments | All three entries with their original scopes. |
| sleep-severity | Partial · Saturday presence loses severe grade and scale | Presence with unknown intensity. Omit if a grade is required. |
| irregular-periods | Unsupported · omit report and report date from starts | No onset or regularity can be inferred. |
| spotting-only | Exact · Monday spotting only | Spotting with onset unanswered. |
| positive-daily-mood | Partial · Tuesday positive loses joyful label and scale | Daily positive only. Neither joy nor a moment follows. |
| date-across-zones | Exact · keep January 1 at day precision | Same calendar day without a clock time across zones. |
| missing-severity | Exact · Wednesday cramps with grade unset | Presence and unanswered severity on the same scale. |

The five exact, three partial and two unsupported expectations depend on target capabilities. Reversing a transfer changes the selection. A daily flag can return exactly to a daily reader but cannot supply an episode to an event-only reader.

## Where platform assumptions fail

The [iOS mapping and Apple references](mappings/healthkit.md) cover one platform. No Android, web or other adapter has been evaluated here. Compare each reader’s actual requirements before applying a row.

- A date-only answer cannot supply required sample times. Midnight can move the day across zones. Keep the answer local when timing is missing.
- The spotting fixture leaves onset unknown. It also lacks confirmation that bleeding occurred outside menstruation. It cannot justify the proposed intermenstrual sample.
- A label-capable reader can retain Friday’s three answers. The iOS 18 State of Mind proposal needs supplied dates and valences. Neither an anxious label nor a positive daily category supplies a numeric score.
- Empty results may reflect limited visibility. Preserve unknowns and source distinctions. Never infer absence or deletion from an empty query.

## Terminology and reuse

The five [worked examples](examples/cases.md) match the first five fixture scenarios. The remaining five cover irregularity, spotting, mood scale reduction, zone changes and an unanswered grade. Review found invented descriptions and case IDs, no personal records or imported code tables. The illustrative labels have no asserted equivalence to a clinical vocabulary.

Apply [repository terms](LICENSE.md) by material. Original examples and fixture data use CC0, review prose uses CC BY 4.0 and checker code uses MIT. Apple identifiers identify API references only. Follow the linked documentation for definitions. No third-party vocabulary rights are asserted. Before adding a code set, document its source, version and redistribution terms. Leave tables out where permission is unclear.

## Coverage and open evidence

The [offline checks](fixtures/README.md) exercise valid and malformed cases, required fields, loss lists, duplicate IDs and local link paths. They cannot judge semantic equivalence, external references or platform behaviour. The matrix is a manual comparison. Source conflicts, repeat delivery, explicit unknown versus blank and hidden cycle onset still need dedicated fixtures.

[Activity impact and sleep-change intensity](proposals/symptom-details.md) remain local pending demonstrated need, consistent interpretation and safe removal. Check older readers, unknown and stripped answers, consent withdrawal, deletion and replay. No key is assigned.

For each platform pair, use invented inputs and independent implementations. Swap writer and reader. Compare readback and display against the selected facts, including precision, source and losses. Check sync and restoration separately. Record draft, commit, OS, SDK, app versions, permissions, direction, expected and observed results and limitations. Keep sensitive details out of public reports under [SECURITY.md](SECURITY.md).
