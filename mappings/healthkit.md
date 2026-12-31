# HealthKit mapping boundaries

Revision 1 · Additive proposal for [draft 0.1](../README.md) · iOS only

Apple links describe the API contract. The read and write rules below are proposed interpretations. OS versions mark API introduction, not tested configurations. **Unverified in both directions** on every device and OS. No live tests, independent round trips, display, sync or restore evidence.

## Before transferring a record

- **Read** only selected types with consent. Apple’s [authorization status](https://developer.apple.com/documentation/healthkit/hkhealthstore/authorizationstatus(for:)) describes sharing permission. A query can show only the app’s own writes or nothing at all. Neither result establishes absence, complete history or read permission.
- **Write** only with explicit selection, HealthKit availability and permission to save that type. Explain partial loss before sending. Keep originals, precision, source and ownership in the authorised journal. Omit unrelated identifiers and private notes. Saving cannot establish what another reader sees.
- **Time** matters in both directions. Preserve supplied category sample start and end dates. Check the [sample type’s duration restrictions](https://developer.apple.com/documentation/healthkit/hksampletype) before writing. Omit invalid intervals without trimming or padding. A calendar day alone supplies neither a clock time nor evidence of all-day duration. Keep it local if dates would need inventing. On import, retain known time zone context and flag an uncertain original day. Midnight alone cannot establish day precision.
- Older readers should skip unavailable types and unknown values, preserving the original where possible. Never default to zero, absence or the nearest known category. A mapping is exact only when all selected meaning survives a verified read back.

## Bleeding

### [Menstrual flow](https://developer.apple.com/documentation/healthkit/hkcategorytypeidentifier/menstrualflow) · iOS 9+

Apple uses an [ordinal amount](https://developer.apple.com/documentation/healthkit/hkcategoryvaluemenstrualflow) and requires [cycle-start metadata](https://developer.apple.com/documentation/healthkit/hkmetadatakeymenstrualcyclestart). Explicit [no flow](https://developer.apple.com/documentation/healthkit/hkcategoryvaluemenstrualflow/none) requires iOS 12+.

**Read** the amount and onset flag independently. Unspecified amount differs from no flow and from a missing sample. Keep a missing flag unknown. The earliest visible interval may be mid-period.

**Write** one known period interval with the flag true, or preserve changing amounts in separate intervals with true at onset and false for known continuations. Omit a sample if the required flag is unknown. Never convert a volume to a grade without a supported correspondence. A grade alone loses measured volume. Before iOS 12 omit explicit no flow.

### [Intermenstrual bleeding](https://developer.apple.com/documentation/healthkit/hkcategorytypeidentifier/intermenstrualbleeding) · iOS 9+

Apple specifies a category value of `notApplicable` for spotting outside menstruation.

**Read** the sample itself as evidence of spotting over the recorded time. It supplies no amount or cycle-start assertion. **Write** only confirmed spotting outside the period with known timing. Amount is lost (partial). An explicit negative or spotting of uncertain relationship to menstruation is unsupported. Never substitute light menstrual flow.

## Symptoms

Apple assigns a scale per type. [Headache](https://developer.apple.com/documentation/healthkit/hkcategorytypeidentifier/headache) and [hot flashes](https://developer.apple.com/documentation/healthkit/hkcategorytypeidentifier/hotflashes) (iOS 13.6+) and [night sweats](https://developer.apple.com/documentation/healthkit/hkcategorytypeidentifier/nightsweats) (iOS 14+) use [severity](https://developer.apple.com/documentation/healthkit/hkcategoryvalueseverity). [Sleep changes](https://developer.apple.com/documentation/healthkit/hkcategorytypeidentifier/sleepchanges) (iOS 13.6+) use [presence](https://developer.apple.com/documentation/healthkit/hkcategoryvaluepresence).

**Read** explicit absence as an answer for that interval only. Preserve ordered grades from mild through severe. Unspecified severity supplies no grade. Presence alone cannot reconstruct intensity. Count distinct reported episodes separately from affected calendar days. A sample spanning a day cannot establish how many episodes occurred.

**Write** only a matching symptom and scale. Use unspecified severity for a confirmed symptom without a grade. Possible warmth cannot establish a hot flash (unsupported). Severe sleep change can convey presence with disclosed loss of severity (partial). Preserve separately timed episodes as separate samples. A count without episode times cannot supply those samples.

## State of Mind · iOS 18+

Apple’s [initializer](https://developer.apple.com/documentation/healthkit/hkstateofmind/init(date:kind:valence:labels:associations:metadata:)) takes a single date, [kind](https://developer.apple.com/documentation/healthkit/hkstateofmind/kind-swift.enum), valence, labels and associations. Apple [explains self-reported valence](https://developer.apple.com/videos/play/wwdc2024/10109/) on a scale from −1 (unpleasant) through 0 (neutral) to +1 (pleasant).

- **Daily mood** (`dailyMood`). Read as an overall reflection for the day. Retain the supplied date without inferring a continuous interval. Write only a daily reflection with a supplied date and compatible valence. Never average momentary entries to fill a gap.
- **Momentary emotion** (`momentaryEmotion`). Read each dated feeling separately. Write each reported moment at its known time with its own valence. A daily summary cannot recover the moments.

For both kinds preserve numeric precision and matching labels and associations. Disclose any dropped descriptors as partial loss. A label alone cannot determine a score. Missing valence, unknown kind or invented timing makes the write unsupported. Skip both kinds before iOS 18.

## Paper checks

Apply the [fictional cases](../examples/cases.md) in both directions, assuming required dates and scores are supplied separately. Monday’s negative headache answer leaves Tuesday unknown. Two Wednesday episodes can return as two events on one day. Thursday’s uncertain warmth yields no sample. Friday’s daily mood and two moments remain three distinct records. Saturday’s sleep change returns with severity unknown. For bleeding, a first visible continuation must return as a continuation even when the onset is hidden. These expectations are review criteria only.
