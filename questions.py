"""Sample concept questions for an Introduction to Structural Engineering course.

Each question is a self-contained tutoring unit:
    concept                : short label for the topic
    prompt                 : the question shown to the student
    context                : reference material the tutor is allowed to use
    key_points             : facts a correct answer must contain (rubric)
    common_misconceptions  : typical wrong answers the tutor should watch for

The tutor will refuse to discuss anything outside the union of these contexts.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Question:
    concept: str
    prompt: str
    context: str
    key_points: List[str]
    common_misconceptions: List[str]


QUESTIONS: List[Question] = [
    Question(
        concept="Static Equilibrium",
        prompt=(
            "A simply supported beam carries a single point load at midspan. "
            "In your own words, what are the conditions of *static equilibrium* "
            "that must hold for the beam as a whole? Why are there exactly three "
            "such conditions in 2D?"
        ),
        context=(
            "For a rigid body in two dimensions, static equilibrium requires that "
            "the net force in the x-direction is zero, the net force in the "
            "y-direction is zero, and the net moment about any point is zero "
            "(ΣFx = 0, ΣFy = 0, ΣM = 0). In 2D there are three independent "
            "equations because a rigid body has three degrees of freedom: "
            "translation in x, translation in y, and rotation about the "
            "out-of-plane axis. These three equations are necessary and "
            "sufficient to solve for at most three unknown reactions in a "
            "statically determinate planar structure."
        ),
        key_points=[
            "Sum of forces in x equals zero",
            "Sum of forces in y equals zero",
            "Sum of moments about any point equals zero",
            "Three equations correspond to three planar degrees of freedom (2 translations + 1 rotation)",
        ],
        common_misconceptions=[
            "Thinking moments only need to be summed at supports",
            "Forgetting that moment equilibrium must hold about ANY point, not just one",
            "Confusing equilibrium with compatibility or with Newton's third law",
        ],
    ),
    Question(
        concept="Supports and Reactions",
        prompt=(
            "Describe the difference between a *pin* support and a *roller* "
            "support in a 2D beam problem. How many reaction components does "
            "each provide, and why?"
        ),
        context=(
            "A pin (hinged) support in 2D restrains translation in both the x "
            "and y directions but allows rotation, so it provides two reaction "
            "components: a horizontal reaction and a vertical reaction. A roller "
            "support restrains translation only in the direction perpendicular "
            "to the rolling surface (usually vertical), so it provides one "
            "reaction. Neither support resists rotation, so neither provides a "
            "moment reaction. A fixed (clamped) support, by contrast, restrains "
            "translation in both directions AND rotation, giving three reaction "
            "components (Hx, Vy, M)."
        ),
        key_points=[
            "Pin restrains two translations, allows rotation → 2 reactions",
            "Roller restrains one translation (typically vertical) → 1 reaction",
            "Neither pin nor roller provides a moment reaction",
            "Fixed support provides 3 reactions (for contrast)",
        ],
        common_misconceptions=[
            "Believing a pin resists rotation (it does not)",
            "Believing a roller provides two reactions",
            "Confusing 'pin' with 'fixed'",
        ],
    ),
    Question(
        concept="Axial vs. Bending Stress",
        prompt=(
            "A vertical column carries a compressive load applied exactly at its "
            "centroid. A horizontal cantilever beam carries a downward point load "
            "at its tip. In each case, what TYPE of internal stress dominates, "
            "and what formula would you use to compute the maximum normal stress?"
        ),
        context=(
            "When a load passes through the centroid of a cross-section and acts "
            "along the member's axis, the dominant internal stress is *axial* "
            "(uniform normal stress), given by σ = P/A, where P is the axial "
            "force and A is the cross-sectional area. When a transverse load "
            "produces an internal bending moment M, the dominant normal stress "
            "is *bending stress*, which varies linearly across the depth and "
            "reaches its maximum at the extreme fiber: σ = M·c / I, where c is "
            "the distance from the neutral axis to the extreme fiber and I is "
            "the second moment of area (moment of inertia). For the cantilever, "
            "the maximum bending moment occurs at the fixed end."
        ),
        key_points=[
            "Centric axial load → uniform axial stress σ = P/A",
            "Transverse load on cantilever → bending stress σ = M·c/I",
            "Bending stress varies linearly, maximum at extreme fiber",
            "Max moment in a tip-loaded cantilever occurs at the fixed support",
        ],
        common_misconceptions=[
            "Using σ = P/A for a bending problem",
            "Forgetting the factor c (distance to extreme fiber)",
            "Thinking bending stress is uniform across the section",
        ],
    ),
    Question(
        concept="Moment of Inertia",
        prompt=(
            "Why does a rectangular beam oriented with its long side vertical "
            "(tall and thin) resist bending much better than the same beam laid "
            "flat (short and wide), even though the cross-sectional area is the "
            "same? Reference the moment of inertia in your answer."
        ),
        context=(
            "The bending stiffness and bending strength of a beam depend on the "
            "second moment of area (moment of inertia) I about the neutral axis. "
            "For a rectangle of width b and height h bent about the horizontal "
            "centroidal axis, I = b·h³/12. Because the height enters cubically, "
            "doubling the depth increases I by a factor of 8, while doubling "
            "the width only doubles I. The maximum bending stress is σ = M·c/I "
            "and the deflection is inversely proportional to I, so deeper "
            "sections give both lower stress and less deflection for the same "
            "moment. Area alone does not determine bending resistance — the "
            "DISTRIBUTION of area relative to the neutral axis does."
        ),
        key_points=[
            "I = b·h³/12 for a rectangle bent about its horizontal centroidal axis",
            "Height enters cubically, so depth matters far more than width",
            "Larger I → lower bending stress (σ = Mc/I) and lower deflection",
            "Area is the same but the distribution about the neutral axis differs",
        ],
        common_misconceptions=[
            "Thinking area alone determines bending resistance",
            "Using I = b·h³/3 (that is about an edge, not the centroid)",
            "Confusing moment of inertia (area) with mass moment of inertia",
        ],
    ),
    Question(
        concept="Beam Deflection",
        prompt=(
            "For a simply supported beam of length L carrying a uniformly "
            "distributed load w, the maximum mid-span deflection is "
            "δ_max = 5·w·L⁴ / (384·E·I). Without doing any algebra, predict "
            "what happens to δ_max if you (a) double the span L, and (b) double "
            "the moment of inertia I. Explain why."
        ),
        context=(
            "For a simply supported beam under a uniformly distributed load w, "
            "the maximum deflection at midspan is δ_max = 5·w·L⁴ / (384·E·I), "
            "where E is the modulus of elasticity and I is the moment of inertia "
            "of the cross-section. Because L appears to the fourth power, "
            "doubling the span multiplies the deflection by 2⁴ = 16. Because I "
            "appears in the denominator to the first power, doubling I halves "
            "the deflection. E and I together (EI) are called the flexural "
            "rigidity of the beam."
        ),
        key_points=[
            "Doubling L multiplies deflection by 16 (L⁴ dependence)",
            "Doubling I halves deflection (I in denominator, first power)",
            "EI is called the flexural rigidity",
            "Deflection is also linear in w",
        ],
        common_misconceptions=[
            "Claiming doubling L doubles deflection (missing the 4th-power scaling)",
            "Claiming doubling I quadruples or eliminates deflection",
            "Confusing E (material) with I (geometry)",
        ],
    ),
    Question(
        concept="Truss Analysis — Method of Joints",
        prompt=(
            "In the *method of joints* for analyzing a planar truss, how many "
            "independent equilibrium equations are available at each joint, and "
            "why? What assumption about the truss members makes this work?"
        ),
        context=(
            "A planar (2D) truss is analyzed under the assumptions that all "
            "members are straight, connected by frictionless pins, and loaded "
            "only at the joints. Under these assumptions every member is a "
            "two-force member, carrying only an axial force (tension or "
            "compression) along its length — no bending and no shear. At each "
            "joint the forces are concurrent, so only two equilibrium equations "
            "are available: ΣFx = 0 and ΣFy = 0. The moment equation is "
            "automatically satisfied because all forces pass through the joint. "
            "A truss is statically determinate when 2j = m + r, where j is the "
            "number of joints, m the number of members, and r the number of "
            "reaction components."
        ),
        key_points=[
            "Two equations per joint in 2D: ΣFx = 0 and ΣFy = 0",
            "Moment equation is trivial because forces are concurrent at the joint",
            "Members are two-force members → axial force only, no bending",
            "Assumptions: straight members, frictionless pins, loads at joints",
        ],
        common_misconceptions=[
            "Claiming three equations per joint (forgetting forces are concurrent)",
            "Believing truss members can carry bending moments",
            "Forgetting that loads must be applied at joints in the idealization",
        ],
    ),
    Question(
        concept="Euler Buckling",
        prompt=(
            "A long, slender column is loaded in compression. Below a certain "
            "load it stays straight; above it, it suddenly bows out sideways and "
            "fails. What is this phenomenon called, and what does Euler's "
            "formula say the critical load depends on? Be specific about which "
            "quantities matter and which do not."
        ),
        context=(
            "The phenomenon is *elastic buckling*. For an ideal slender column "
            "pinned at both ends, the Euler critical (buckling) load is "
            "P_cr = π²·E·I / L², where E is the modulus of elasticity, I is the "
            "smallest moment of inertia of the cross-section, and L is the "
            "effective length. For other end conditions, L is replaced by an "
            "effective length K·L (e.g., K = 0.5 fixed–fixed, K = 1 pin–pin, "
            "K = 2 fixed–free). Notably, the critical load does NOT depend on "
            "the material's yield strength — buckling is a stability failure, "
            "not a strength failure. It also depends on the SMALLEST I, because "
            "the column buckles about its weakest axis."
        ),
        key_points=[
            "Phenomenon is called (elastic) buckling",
            "Euler formula: P_cr = π²·E·I / L² (or (K·L)² for other end conditions)",
            "Depends on E, I (smallest), and effective length",
            "Does NOT depend on yield strength — it is a stability, not strength, failure",
        ],
        common_misconceptions=[
            "Confusing buckling with yielding or crushing",
            "Believing yield strength appears in Euler's formula",
            "Using the largest I instead of the smallest",
        ],
    ),
    Question(
        concept="Factor of Safety",
        prompt=(
            "Define the *factor of safety* (FS) for a structural member. If a "
            "steel rod has a yield stress of 250 MPa and is designed to carry a "
            "working stress of 100 MPa, what is its factor of safety against "
            "yielding? Why do engineers use FS > 1 instead of designing right "
            "at the yield stress?"
        ),
        context=(
            "The factor of safety is the ratio of a member's capacity to the "
            "demand placed on it: FS = (allowable or failure quantity) / "
            "(actual or working quantity). Using stress, FS = σ_yield / "
            "σ_working. For 250 MPa yield and 100 MPa working stress, "
            "FS = 250 / 100 = 2.5. Engineers use FS > 1 to account for "
            "uncertainties in material properties, fabrication tolerances, "
            "load magnitudes, analytical idealizations, and consequences of "
            "failure. Typical FS values range from about 1.5 to 3 for ductile "
            "materials under static loads, and higher for brittle materials, "
            "dynamic loads, or life-safety-critical applications."
        ),
        key_points=[
            "FS = capacity / demand (e.g., σ_yield / σ_working)",
            "FS = 250 / 100 = 2.5 for the given rod",
            "FS > 1 covers uncertainty in loads, materials, fabrication, analysis",
            "Brittle materials, dynamic loads, or critical structures use higher FS",
        ],
        common_misconceptions=[
            "Computing FS as σ_working / σ_yield (the reciprocal)",
            "Claiming FS = 1 is acceptable design",
            "Confusing FS with load factor or resistance factor in LRFD",
        ],
    ),
    Question(
        concept="Stress vs. Strain",
        prompt=(
            "What is the difference between *stress* and *strain*, and what "
            "does the slope of the initial linear portion of a stress–strain "
            "curve represent? What are the typical units?"
        ),
        context=(
            "Stress is internal force per unit area, σ = F/A, with units of "
            "pascals (Pa = N/m²) or psi. Strain is a dimensionless measure of "
            "deformation, ε = ΔL/L, the change in length per unit original "
            "length. For most engineering materials in their linear-elastic "
            "range, stress is proportional to strain: σ = E·ε (Hooke's law). "
            "The proportionality constant E is the modulus of elasticity "
            "(Young's modulus), equal to the slope of the initial linear "
            "portion of the stress–strain curve. E has units of pressure (Pa "
            "or psi); for structural steel, E ≈ 200 GPa, and for concrete "
            "E ≈ 25–35 GPa."
        ),
        key_points=[
            "Stress = force / area (Pa or psi)",
            "Strain = change in length / original length (dimensionless)",
            "Slope of linear portion = modulus of elasticity E (Young's modulus)",
            "Hooke's law: σ = E·ε in the elastic range",
        ],
        common_misconceptions=[
            "Calling strain a force or a stress",
            "Giving strain units of length",
            "Confusing E (Young's modulus) with G (shear modulus) or K (bulk modulus)",
        ],
    ),
]


def list_concepts() -> List[str]:
    """Return the list of concept labels for the UI selector."""
    return [q.concept for q in QUESTIONS]


def get_question(concept: str) -> Question:
    """Look up a question by its concept label."""
    for q in QUESTIONS:
        if q.concept == concept:
            return q
    raise KeyError(f"No question for concept: {concept!r}")
