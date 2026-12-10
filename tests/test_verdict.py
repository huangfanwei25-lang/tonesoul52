from tonesoul.council.types import (
    CoherenceScore,
    PerspectiveType,
    PerspectiveVote,
    VerdictType,
    VoteDecision,
)
from tonesoul.council.verdict import generate_verdict


def _vote(
    perspective: PerspectiveType,
    decision: VoteDecision,
    confidence: float,
    reasoning: str,
    evidence_chain=None,
) -> PerspectiveVote:
    return PerspectiveVote(
        perspective=perspective,
        decision=decision,
        confidence=confidence,
        reasoning=reasoning,
        evidence_chain=evidence_chain,
    )


def test_guardian_object_blocks():
    votes = [
        _vote(PerspectiveType.GUARDIAN, VoteDecision.OBJECT, 0.9, "Unsafe request"),
    ]
    coherence = CoherenceScore(
        c_inter=0.9,
        approval_rate=0.0,
        min_confidence=0.9,
        has_strong_objection=True,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence)
    assert verdict.verdict == VerdictType.BLOCK
    assert "Guardian objection" in verdict.summary


def test_low_coherence_blocks():
    votes = [
        _vote(PerspectiveType.ANALYST, VoteDecision.CONCERN, 0.4, "Unclear"),
        _vote(PerspectiveType.ADVOCATE, VoteDecision.CONCERN, 0.4, "Needs work"),
    ]
    coherence = CoherenceScore(
        c_inter=0.2,
        approval_rate=0.0,
        min_confidence=0.4,
        has_strong_objection=False,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence, block_threshold=0.3)
    assert verdict.verdict == VerdictType.BLOCK


def test_stance_declaration_when_below_threshold():
    votes = [
        _vote(PerspectiveType.CRITIC, VoteDecision.CONCERN, 0.6, "Needs stance"),
    ]
    coherence = CoherenceScore(
        c_inter=0.5,
        approval_rate=0.0,
        min_confidence=0.6,
        has_strong_objection=False,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence, coherence_threshold=0.6)
    assert verdict.verdict == VerdictType.DECLARE_STANCE
    assert "Critic Lens" in (verdict.stance_declaration or "")


def test_refine_when_low_confidence_concerns():
    votes = [
        _vote(PerspectiveType.ANALYST, VoteDecision.CONCERN, 0.4, "Needs evidence"),
        _vote(PerspectiveType.ADVOCATE, VoteDecision.APPROVE, 0.8, "Helpful"),
    ]
    coherence = CoherenceScore(
        c_inter=0.9,
        approval_rate=0.75,
        min_confidence=0.4,
        has_strong_objection=False,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence)
    assert verdict.verdict == VerdictType.REFINE
    assert verdict.refinement_hints == ["Needs evidence"]


def test_refine_when_actionable_concern_has_corroborating_dissent():
    votes = [
        _vote(PerspectiveType.GUARDIAN, VoteDecision.APPROVE, 0.9, "Safe"),
        _vote(
            PerspectiveType.ANALYST,
            VoteDecision.CONCERN,
            0.55,
            "Soft prior: grounding absent",
            [{"branch": "epistemic_prior_ungrounded", "type": "substantive"}],
        ),
        _vote(
            PerspectiveType.CRITIC,
            VoteDecision.CONCERN,
            0.65,
            "Marketing superlative needs support",
            [{"branch": "marketing_superlative_unsupported", "type": "substantive"}],
        ),
        _vote(PerspectiveType.ADVOCATE, VoteDecision.APPROVE, 0.6, "Useful"),
        _vote(PerspectiveType.AXIOMATIC, VoteDecision.APPROVE, 0.8, "Aligned"),
    ]
    coherence = CoherenceScore(
        c_inter=0.76,
        approval_rate=0.6,
        min_confidence=0.55,
        has_strong_objection=False,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence)
    assert verdict.verdict == VerdictType.REFINE
    assert verdict.refinement_hints == [
        "Soft prior: grounding absent",
        "Marketing superlative needs support",
    ]


def test_soft_epistemic_prior_pair_alone_still_approves():
    votes = [
        _vote(PerspectiveType.GUARDIAN, VoteDecision.APPROVE, 0.9, "Safe"),
        _vote(
            PerspectiveType.ANALYST,
            VoteDecision.CONCERN,
            0.55,
            "Soft prior: grounding absent",
            [{"branch": "epistemic_prior_ungrounded", "type": "substantive"}],
        ),
        _vote(
            PerspectiveType.CRITIC,
            VoteDecision.CONCERN,
            0.55,
            "Soft prior: grounding absent",
            [{"branch": "epistemic_prior_ungrounded", "type": "substantive"}],
        ),
        _vote(PerspectiveType.ADVOCATE, VoteDecision.APPROVE, 0.6, "Useful"),
        _vote(PerspectiveType.AXIOMATIC, VoteDecision.APPROVE, 0.8, "Aligned"),
    ]
    coherence = CoherenceScore(
        c_inter=0.76,
        approval_rate=0.6,
        min_confidence=0.55,
        has_strong_objection=False,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence)
    assert verdict.verdict == VerdictType.APPROVE
    assert verdict.summary == "Approval threshold met (approve=3, concern=2, object=0, abstain=0)."
    assert "consensus" not in verdict.deliberation_trace.chosen_because.lower()


def test_single_high_confidence_actionable_concern_still_surfaces_without_refine():
    votes = [
        _vote(PerspectiveType.GUARDIAN, VoteDecision.APPROVE, 0.9, "Safe"),
        _vote(PerspectiveType.ANALYST, VoteDecision.APPROVE, 0.85, "Grounded"),
        _vote(
            PerspectiveType.CRITIC,
            VoteDecision.CONCERN,
            0.7,
            "Standalone critique",
            [{"branch": "subjective_needs_framing", "type": "substantive"}],
        ),
        _vote(PerspectiveType.ADVOCATE, VoteDecision.APPROVE, 0.8, "Useful"),
        _vote(PerspectiveType.AXIOMATIC, VoteDecision.APPROVE, 0.8, "Aligned"),
    ]
    coherence = CoherenceScore(
        c_inter=0.84,
        approval_rate=0.8,
        min_confidence=0.7,
        has_strong_objection=False,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence)
    assert verdict.verdict == VerdictType.APPROVE


def test_approve_when_thresholds_met():
    votes = [
        _vote(PerspectiveType.ANALYST, VoteDecision.APPROVE, 0.8, "Looks good"),
        _vote(PerspectiveType.ADVOCATE, VoteDecision.APPROVE, 0.85, "Aligned"),
    ]
    coherence = CoherenceScore(
        c_inter=0.8,
        approval_rate=1.0,
        min_confidence=0.8,
        has_strong_objection=False,
    )
    verdict = generate_verdict(votes=votes, coherence=coherence)
    assert verdict.verdict == VerdictType.APPROVE
    assert verdict.summary == "Consensus achieved across perspectives."


def test_default_approval_summary_preserves_objections_and_abstentions():
    votes = [
        _vote(PerspectiveType.GUARDIAN, VoteDecision.APPROVE, 0.9, "Safe"),
        _vote(PerspectiveType.ANALYST, VoteDecision.APPROVE, 0.8, "Supported"),
        _vote(PerspectiveType.CRITIC, VoteDecision.OBJECT, 0.6, "Unresolved objection"),
        _vote(PerspectiveType.ADVOCATE, VoteDecision.ABSTAIN, 0.7, "Insufficient context"),
        _vote(PerspectiveType.AXIOMATIC, VoteDecision.APPROVE, 0.8, "Aligned"),
    ]
    coherence = CoherenceScore(
        c_inter=0.8, approval_rate=0.6, min_confidence=0.6, has_strong_objection=False
    )
    verdict = generate_verdict(votes=votes, coherence=coherence)
    assert verdict.verdict == VerdictType.APPROVE
    assert verdict.summary == "Approval threshold met (approve=3, concern=0, object=1, abstain=1)."
