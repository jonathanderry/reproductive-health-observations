# Should symptom records carry activity impact or sleep-change intensity?

**Defer both proposals. Unverified in both directions.** Keep these details
local for now. Each could preserve a distinction that the
[HealthKit symptom mapping](../mappings/healthkit.md#symptoms) loses, but
neither has evidence of independent readback or safe removal. This review
defines no keys or namespace and changes no exchange rules.

## Two questions a person could answer

Both answers belong to the person reporting the symptom. Each applies to
one confirmed symptom over its recorded interval. Preserve the original
time precision and source. Accept only a directly reported grade on the
same scale. The grades are ordered categories with no numeric spacing.
A missing answer supplies no grade.

### Activity impact

How much did this symptom interrupt usual activities? The proposed answers
are **no interruption**, **activities adjusted** (continued with changes)
and **activities stopped** (could not continue). An explicit answer of no
interruption still allows a severe symptom. A workout gap cannot answer
this question.

Suppose a person reports a mild headache and stops rehearsing. A reader
that understands both answers could recover mild severity and stopped
activities independently. With consent to the loss, send only the native
mild headache today. That transfer is **partial**. On return, keep mild
severity and leave impact unknown. Raising severity to severe would change
the person's answer. Impact alone cannot establish a headache.

### Sleep-change intensity

How pronounced was the reported change from usual sleep? The proposed
answers are **mild**, **moderate** and **severe**, as judged by the person.
They convey neither direction nor hours slept. Sleep duration alone cannot
supply this judgement.

Suppose a person reports a moderate change while keeping their usual
routine. A reader that understands the grade could recover both presence
and moderate intensity. With consent to the loss, send native sleep-change
presence alone today (**partial**). On return, preserve presence and leave
intensity unknown. A reader requiring a grade must omit the observation.
An unchanged routine supplies no intensity grade.

## Compatibility and rejection

Apply the [loss rules](../specification/core.md) separately to each direction.
Assume valid native timing and permission for the base observation.

| Fictional exchange for either detail | Expected read | Expected return |
|---|---|---|
| A future writer includes a recognised, consistent answer | A capable reader retains the answer with its original observation. | Return the same grade only with permission and matching scope. |
| An older writer supplies only the native record | A newer reader leaves the detail unknown. | Return only the native record. |
| An older reader ignores the detail, or a reader encounters an unknown grade | Use the valid native answer alone. Disclose loss of the selected detail. | If stripped, the detail stays unknown. Never substitute the lowest grade. |
| A grade accompanies explicit symptom absence | Flag the conflict and withhold the grade. Keep the source claims separate. | Never convert absence into presence or forward the conflicting pair as resolved. |

**Reject** a proposed encoding of “I may have slept differently” as definite
sleep change with an optional intensity answer intended to signal doubt.
An older reader would count an affected day. Returning that record would
erase the uncertainty. The mapping is **unsupported**. Send no sample and
leave the receiving day unanswered.

## Disclosure and removal

A reader permitted to see the sample might also see attached details.
Stopped activities could reveal functional limitations. A pronounced sleep
change could reveal distress. A downstream copy might outlive access.
Even the native fallback reveals the symptom and its timing.

Default each detail off. Preview the native answer, each added disclosure,
possible onward access and any loss. Obtain separate opt-in for each detail
and destination. If the person declines a detail, send the base only if
they accept that fallback. Otherwise skip the transfer. Omission must not
signal whether a person declined, never answered or used an older writer.

Withdrawal stops future sharing of the affected detail. For a removal
request, clear authorised local copies and prevent stale retries from
restoring them. Only the owning writer may change its shared records.
If removing a detail requires replacing a sample, obtain permission for
that operation and verify the retained native answer and absence of
duplicates. If safe removal is unavailable, report the remaining exposure.
Never delete another source's record. On confirmed deletion of a parent,
remove its linked details from controlled replicas and prevent replay.
An empty query alone cannot confirm deletion. Report unreachable copies
and unverified backup removal separately.

## Evidence needed before reconsideration

1. For each question, show an independent reader needs the distinction,
   check current native alternatives and establish that people interpret
   the grades consistently. Prefer a native representation if it suffices.
2. Use invented observations and independently implemented readers and
   writers. Swap roles and repeat both examples and every compatibility
   case, including rejection. Check original scope, source, grade, day
   counts and loss notices. Confirm omission leaves no reason marker.
3. Test consent refusal, withdrawal, failed replacement, deletion and
   offline replay. Inspect what another authorised reader can see. Check
   sync and restoration separately for lost details and reappearing data.
4. Record draft and commit, platform and SDK, writer and reader versions,
   permissions, direction, expected and observed results and limitations.
   Keep unsupported claims unverified. Reject any design that relies on
   the optional answer to make the native observation truthful.

## Revision history

Revision 1 · Initial [issue #5](https://github.com/jonathanderry/reproductive-health-observations/issues/5)
evaluation against draft 0.1. No migration or breaking change.
