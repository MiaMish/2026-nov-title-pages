# Euclid use and advertised mediation: research design and baseline

23 November 2026. This directory preserves the initial baseline and proposed design. The subsequently completed first-study coding is in [../euclid-use/README.md](../euclid-use/README.md), with the author-requested scoped extension now in the dataset. The baseline tables here are not the new functional results. The second mediation study remains proposed.

## Questions and populations

1. How do title pages of other mathematical works explicitly invoke Euclid, and for what advertised purpose? The initial population is the 52 active other-mathematical items with existing source-reviewed `tp_euclid_named=yes`. This is 52 of 490 reviewed other-mathematical items, from 497 active items. Seven lack complete reviews: absence of coding is not absence of Euclid. Existing historical `euclid_reference_type` assignments do not determine membership or supply new functional decisions.
2. Which acts of mediation do Elements title pages advertise, and how do their frequencies differ from other mathematical title pages? Compare 278 active Elements with 497 active other mathematical items; source-reviewed coverage is 272 and 490 respectively. Retained reprints count individually. The fixed 30 held items are excluded. Frozen historical research matrices remain untouched.

The comparison group for the primary contrast is other mathematics, not the inclusive 775-item corpus, which contains the Elements. An inclusive-corpus descriptive rate can be reported separately. The unit is the selected title leaf attached to each bibliographic item, not unique work or representative group.

## Study 1: proposed overlapping functional codes

These are proposals for a new reading, not completed assignments. Read each complete available title text and retain a literal quotation, offsets, source status, rationale, and target for each positive. Record yes/no/uncertain separately from unassessed. Existing image-based reviews may support interpretation, but a new text reading does not itself claim a new image inspection.

| Proposed code | Inclusion and boundary |
|---|---|
| Authority or legitimation | Euclid explicitly supplies credibility, warrant or an authoritative standard; his name alone is insufficient. |
| Foundation or prerequisite | Euclid supplies principles, a grounding or an instructional starting point for another mathematical project. |
| Demonstrative or methodological model | Euclidean proof, order or procedure is expressly adopted as a way of treating other material. |
| Extraction or reuse of a textual component | Specified Euclidean books, propositions or material are selected or incorporated. Merely naming Euclid does not establish extraction. |
| Foundation for practical geometry or another application | Euclidean material is explicitly connected to measuring, surveying, military work, arts or another stated task. A practical subject and Euclid appearing independently are insufficient. |
| Reorganization or system building | Euclidean material or order is explicitly recast within a new arrangement, synthesis or mathematical curriculum. |
| Correction, contestation or alternative | Euclid or an identifiable Euclidean procedure is expressly corrected, challenged or replaced. |
| Commentary or interpretive object | Euclid is the stated object of exposition, interpretation or explanation within this other-mathematical item. |
| Accompanying or collected Euclidean work | A Euclidean text is advertised as a distinct included component; record which work, including works beyond the Elements. |
| Bare identification / function unresolved | Euclid is named but the title wording does not support a more specific functional inference. |

Keep textual relationship (e.g. extract, included work) and advertised purpose (e.g. authority, practical foundation) as separate dimensions. Codes overlap. Preserve residual readings and revise the proposed scheme explicitly if they reveal a further recurring function. Do not force historical contextual knowledge into title-page evidence. A bibliographic category mismatch is a research observation, not permission to reclassify an item.

## Study 2: acts, targets and strength of intervention

The baseline exports nine existing reviewed categories in `existing_mediation_comparison.csv`. They describe advertised features and are not all sufficient evidence for an actively transformed text.

For a new intervention reading, record each act's printed agent where given, object/target, exact verb phrase, and whether a changed text, proof or presentation is actually claimed. Compare mediation of the advertised mathematical material in both groups on the same rule; also code whether Euclid is the specific target. Within Elements, generic additions to a volume must not automatically become additions to Euclid's text.

Candidate acts are linguistic transfer; commentary/explanation; correction/revision; additions/augmentation; selection/extraction; explicit abridgment; restoration; collation/textual criticism; new/revised/supplied demonstrations; reordering/recomposition; practical adaptation; and visual or notational recasting. New acts require an evidence-based reading across both groups before rates can be calculated. Keep them separate from contextual audience, institutional credentials, language of publication, and general promises of ease or usefulness.

Important refinements:

- Demonstrations advertised does not establish that proofs are new or revised.
- Limited numbered book coverage does not establish deliberate extraction or abridged propositions. Retain it as its own subtype.
- Brevity alone does not establish abridgment.
- Restoration rhetoric does not establish a philological procedure.
- Parallel languages do not establish a translation act.
- The existing symbolic-method category includes terminology aids and calendrical notation; it is too broad to stand unqualified for mathematical recasting.
- A reprint can advertise mediation inherited from an earlier edition. Count the advertised act on each item without claiming a newly performed intervention at each printing.
- No advertised act means no qualifying claim on the selected title page, not proof that the text was merely reprinted or unchanged.

## Comparisons and reporting

For each category show total items, yes, no, uncertain, missing, and yes/(yes+no). The percentage-point difference is Elements minus other mathematics. Also retain yes/total as the explicitly labelled proportion of all active items with an observed positive, not a rate treating missing evidence as negative. Baseline rates are descriptive and unadjusted; they do not establish an independent genre effect.

After functional coding, report overlap and the proportion advertising at least one qualifying intervention, using a rule that handles unresolved acts explicitly: any yes is positive; all assessed no is negative; otherwise unresolved. Do not create an overall mediation score by simply summing heterogeneous categories.

Examine period, language, printing place, title-text length and known reprint relationships before explaining differences. Match or stratify where coverage permits; report sparse groups rather than forcing a large model. Title length is a presentation/opportunity measure and may itself be part of the phenomenon. Full-corpus item rates are primary; any sensitivity analysis using reprint groups must be supplementary and must not change active corpus counts. Avoid treating reprints as statistically independent intellectual inventions.

No new counts of proposed functions/acts are valid until the reading is complete. Report wording concerns title-page presentation, not actual readership, classroom use, textual originality or full contents.

## Files and reproduction

- `existing_mediation_comparison.csv`: existing category decisions only; not results of the proposed refined intervention coding.
- `euclid_named_other_items.csv`: 52-item inventory; new functional coding explicitly not started.
- `euclid_named_other_reading_packet.md`: complete distributed title texts and existing relation rationales for those items.
- `input_manifest.json`: exact input hashes, counts and denominator rule.

Run `python3 research/scripts/build_euclid_mediation_baseline.py` from the repository root. This deliberately uses current release tables as named inputs for a new research analysis; it does not replace historical research inputs or write to the release. Re-running against changed release files is a new input snapshot, detectable from the hashes.

The pre-work release boundary check reports existing differences from the preserved baseline. This study neither acknowledges those differences for the author nor resets that baseline. Promotion of eventual accepted coding/results into the release requires explicit review and a manuscript-impact record in `research/release-control/CHANGES.md`.
