# Roadmap

## Phase 0 · Repository foundation

Ship the portable layout, the `turkish-kvkk` scope preview, validation, contributor guides and distribution instructions. Record evidence for every install, activation or listing claim.

## Phase 1 · KVKK evidence and source review

Phase 1.1 implements [Stage 1 business discovery](../skills/turkish-kvkk/references/stage-1-business-discovery.md) as a read-only review. It produces five linked outputs, including preliminary data flows, preliminary roles and open items. [Synthetic scenarios](../tests/stage-1/README.md) cover the Stage 1 workflow.

Phase 1.2 adds a Stage 1 Markdown checker, a bilingual skill-routing matrix and synthetic checks for provenance, disclosure and trust boundaries. The [evaluation guide](../tests/stage-1/README.md) describes the procedure for testing additional clients, and the [compatibility guide](compatibility.md) records client observations.

Phase 1.3 integrates Stage 2 processing activity identification in `turkish-kvkk` `0.3.0`. Stage 2 reuses the Stage 1 record IDs and produces a preliminary master inventory with linked data categories, purposes, operations, lifecycle and open items. The methodology is under renewed legal review. [Stage 2 methodology](../skills/turkish-kvkk/references/stage-2-processing-activities.md) · [Evaluation](../tests/stage-2/README.md)

Phase 1.4 adds a draft Stage 3 preview for activity-level role assessment. It connects six report outputs to the Stage 2 inventory and records separate factual and legal statuses, sources and scoped handoffs. The legal team will review the methodology and source findings before a version is approved. Stages 4–8 remain planned. [Stage 3 methodology](../skills/turkish-kvkk/references/stage-3-legal-roles.md) · [Source review](stage-3-source-review.md) · [Evaluation](../tests/stage-3/README.md)

Phase 1.5 prepares `turkish-kvkk` `0.4.0` for legal review. It applies the nine Stage 2 corrections, distinguishes the Stage 1 starting threshold from the Stage 2 handoff, records evidence limits by environment and preserves dated revisions across activity splits or mergers. Stage 3 uses the revised handoff. [Acceptance evidence](../tests/stage-2/README.md#phase-15-acceptance-evidence) · [Legal review brief](küb-docs/history/phase-1.5-hukuk-inceleme-promptu.md)

Phase 1.6 closes Stage 3 legal review on 26 November 2026. Counsel approved the role methodology, report template and activity-level handoff and confirmed the existing Stage 2 approval. Live Codex CLI validation remains open for technical release and live-use acceptance. [Counsel decision](küb-docs/history/asama3-kapanıs.md) · [Verification record](../tests/stage-3/README.md)

Stage 4 closed legal review on 26 November 2026. Counsel found all seven corrections satisfied and approved the `turkish-kvkk` `0.5.0` methodology and template for draft candidate assessment in scopes with matching Stage 2 and Stage 3 decisions. The template tracks element-level evidence, legitimate interest indicators, Article 6(4) evidence status and documented counsel decisions. Natural and explicit Codex CLI runs verified the blocked handoff on the current synthetic chain. [Closure decision](küb-docs/history/asama4-kapanıs.md) · [Counsel-approved methodology](../skills/turkish-kvkk/references/stage-4-processing-conditions.md) · [Live verification](../tests/stage-3/README.md#live-stage-4-and-stage-5-checks)

Stage 5 closed legal review on 26 November 2026 for real-case intake and preparation and synthetic methodology review in unreleased `turkish-kvkk` `0.6.0`. The `0.7.0` preview implements the conditions from that decision for candidate drafts submitted to counsel. It requires matched Stage 2 and Stage 3 handoffs, an operation-specific Stage 4 record and sufficient transfer facts. Standard contract controls include the default notifier, text integrity and signatures on the Turkish text. [Closure decision](küb-docs/history/asama5-kapanis.md) · [Stage 5 intake](../skills/turkish-kvkk/references/stage-5-intake.md) · [Masked intake scenario](../tests/stage-5/fixtures/masked-stage-5-input.md) · [Remote support example](../tests/stage-5/samples/remote-support-stage-5-intake.md)

Stage 6 closed on 27 November 2026 for limited real-case intake and factual preparation. Counsel accepted the scope of `0.8.2` and cleared Stage 7 design and synthetic preparation. Substantive Stage 6 real-case drafts require evidence for the requested operation and separate approval for a future version. The operation-date comparison with the central legislation text remains open. [`0.8.1` closing decision](küb-docs/history/asama6-kapanisimsibisey.md) · [`0.8.2` decision](küb-docs/history/efekalpkubra.md) · [Regression scenarios](../tests/stage-6/README.md)

Stage 7 covers privacy notices, data subject requests, recipient notifications, provider contracts and breach communication. The first legal review on 30 November 2026 approved continued design and synthetic development and conditionally accepted real-case factual preparation within earlier handoff limits. It did not approve substantive real-case drafts. The `0.9.0` revision corrects the complaint period calculation under Decision 2019/9, adds data categories and the 2026/347 separation to the notice template, lists the valid application channels and records each request separately. It also adds Stage 7 routing to the skill. The `0.9.0` revision review accepted the handoff, the 2019/9 algorithm, the source verification and the real-case limit, and requested further corrections. The `0.9.1` revision rejects consent requested alongside another processing condition, flags general notices and vague recipient wording and separates the response deadline, the opening of the complaint route and the final complaint date. It adds the designated application method and its accessibility, the mandatory elements of an application and procedural replies to incomplete applications. Weekend and holiday deadlines are flagged without automatic extension. The archive comparison and the amendment check for the Tebliğ remain open. [Methodology review](küb-docs/history/asama7.md) · [`0.9.0` review](küb-docs/asama7-revizyon.md) · [`0.9.1` review brief](küb-docs/asama-7-0.9.1-inceleme-promptu.md) · [Earlier briefs](küb-docs/history/asama-7-revizyon-inceleme-promptu.md) · [Synthetic scenarios](../tests/stage-7/README.md)

Further Phase 1 work includes the following.

1. Complete Stage 3 live report validation. Capture skill and reference reads, validator results, project file snapshots and trace safety checks.
2. Verify the operation-date legal source chain and obtain separate approval for any future Stage 6 substantive draft scope.
3. Obtain counsel re-review of the `0.9.1` Stage 7 revision, settle the deadline rule for weekends and holidays, complete the article-level Tebliğ comparison and record any approved scope for substantive real-case drafts.
4. Test install and removal, explicit invocation and automatic selection across named client versions. Evaluate Turkish and English prompts, including cases outside the skill's scope. After publication, check catalog results independently.

## Later

Expand the KVKK workflow to cover risk assessment, document drafting and audit report templates with review. Consider separate skills for Turkish legal research, contracts, consumer law and e-commerce law as their scopes and maintainers become clear.
