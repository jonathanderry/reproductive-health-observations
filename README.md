# Reproductive Health Observations

Independent working draft 0.1. Original interpretation rules for applications exchanging personal observations. No clinical guidance, certification, new record types or required network service.

## Preserve meaning across apps

For each transfer, state which observation was selected, the source scale, time precision and whether the receiving system can recover each part. Keep provenance in the authorised journal. Never export unrelated identifiers.

- **Exact** means every selected detail can be read back with the same meaning.
- **Partial** means a truthful subset survives. Name the lost details before sending.
- **Unsupported** means the receiving representation would change the meaning. Omit the observation.
- **Unverified** means evidence is missing. Identify which direction or environment needs testing.

A missing entry is not an explicit negative. Keep uncertain sensations distinct from confirmed symptoms. Preserve the original calendar day without inventing a clock time. Never infer period onset from spotting. Daily mood and momentary emotions remain separate. Distinguish counts of events from counts of days.

An optional extension may qualify a valid native record only if ignoring the extension leaves a truthful record. Document the benefit, disclosure to other readers, omission behaviour and test results before proposing a key. Never assume that write success proves another reader, sync or restoration will preserve the field.

See [fictional cases](examples/cases.md). See [licensing](LICENSE.md) and [how to contribute](CONTRIBUTING.md).
