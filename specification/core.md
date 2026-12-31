# Observation meaning and loss reporting

Working draft 0.1 · [CC BY 4.0](../LICENSE.md)

Before a transfer, identify the observations and details selected for exchange.
Include their subject matter, answer, certainty, original scale and units where
applicable, time scope, precision and source distinctions. Assess that selection
in one direction at a time. Keep the selection fixed when reporting loss.

## Interpret an observation

- **Explicit negative** means someone recorded absence for a particular
  observation and time scope. Count it as answered. A negative at one moment
  says nothing about the rest of the day.
- **Unknown** means the answer cannot be determined. A blank contributes
  neither an answered day nor an affected day. Preserve the difference between
  an explicit “I don't know” response and no response when available. Neither
  establishes absence.
- **Uncertainty** belongs to the claim. Preserve what was sensed and how sure
  the source was about its interpretation. Possible warmth cannot establish
  a definite hot flash. Spotting alone cannot establish period onset.
- **Conflict** exists when sources make incompatible claims about the same
  observation over the same scope. Keep both accounts with their origins.
  Flag the disagreement and leave the combined answer unresolved. Arrival
  order gives neither account priority. A blank supplies no competing claim.

## Keep time and identity intact

Preserve the calendar date as recorded, including calendar and time zone or
offset when supplied. Keep a date alone as a date. Never supply midnight or
move the day to match a reader's time zone. For a timed event, retain the
original precision and distinguish an instant from an interval. A display
conversion must leave the original date recoverable for day counts. Report
any rounding or lost context. Never imply finer precision than the source.

Keep a daily reflection separate from momentary events. Count distinct
episodes separately, even when their values and recorded times coincide.
For one observation type, count each original day with confirmed presence
once as affected. A daily presence answer establishes no episode count.

Keep enough provenance in the authorised journal to tell who or what made
each claim and which original entry it came from. A forwarding reader does
not become the origin. Count a known repeat delivery of the same entry once.
If identity is unresolved, retain the accounts separately and mark the
distinct event count unknown. Do not deduplicate by date and value alone.
Disclose only authorised source details needed for the transfer. Report
lost distinctions without exposing private identifiers.

## Report each direction

Name the source, destination, direction and reader capabilities assumed.
Describe what the reader can recover and what it cannot. Apply the
[overview](../README.md) terms on two separate axes.

**Fidelity** describes the proposed mapping.

- **Exact** preserves the meaning of every selected detail on readback.
- **Partial** preserves a truthful subset. Name each lost detail and its
  consequence before sending. Never fill gaps on the return trip.
- **Unsupported** applies when no truthful representation of the observation
  survives. Omit it and explain which claim would change.

Apply the same test to older readers that ignore optional information.
If ignoring it turns a possible symptom into a definite one, omit the
observation for that reader.

**Verification** describes evidence for that assessment. Mark a direction
**unverified** wherever evidence is missing, even for a proposed exact
mapping. Identify the missing check. For tested claims, record the reader
and writer versions, environment, selection, expected and observed readback,
and whether they agree. Report discrepancies and revise fidelity to reflect
observed loss. A successful write alone leaves readback unverified. Check
reverse transfer, sync and restoration separately if claimed.

## Two directional counterexamples

1. **Episodes to a daily flag.** Wednesday's two night sweats become one
   affected day. This is partial because the count is lost. In reverse, a
   reader that can store daily presence can preserve the flag exactly. A
   reader requiring individual episodes must omit it. Creating one episode
   invents a count.
2. **Severity to presence.** Saturday's severe sleep change becomes presence
   only. This is partial because the severity is lost. In reverse, a reader
   requiring a severity grade cannot accept presence alone. Choosing even the
   lowest grade makes an unsupported claim.

## Review of the fictional cases

These are proposed interpretations of the [five cases](../examples/cases.md).
Both directions remain unverified in software.

| Case | Forward expectation | Reverse expectation |
|---|---|---|
| Monday and Tuesday | Preserve Monday's negative and Tuesday's blank. One answered day, zero affected days. | Restore only Monday's answer. A zero affected-day total alone cannot identify the answered day. |
| Wednesday | Preserve two episodes on one affected day, or disclose count loss for a daily flag. | Recover two only from the separate episodes. Keep a flag at day scope. |
| Thursday | Omit possible warmth from a definite-only destination as unsupported. | Omission leaves the answer unknown. It cannot restore the sensation or establish absence. |
| Friday | Preserve one pleasant daily reflection and two anxious moments separately. | Recover all three at their original scopes. An average cannot reconstruct them. |
| Saturday | Disclose severity loss before sending presence alone. | Retain presence with severity unknown where allowed. Otherwise omit. |

## Revision history

0.1 — Initial interpretation and loss reporting proposal. No change to
existing representations.

2026-12-31 · 0.1 editorial revision 1 (previously 0.1 initial text) —
[Draft review and loss matrix](../REVIEW.md) for
[issue #7](https://github.com/jonathanderry/reproductive-health-observations/issues/7).
No change to exchange meaning or compatibility.
