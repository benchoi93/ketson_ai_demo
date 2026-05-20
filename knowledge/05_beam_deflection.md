---
topic: Beam Deflection
source: Course reference notes — Introduction to Structural Engineering
---

## The Euler–Bernoulli beam equation

For a slender beam in pure bending, the elastic curve v(x) (the lateral deflection of the neutral axis as a function of position along the span) satisfies

    E · I · d⁴v/dx⁴ = w(x)

where E is the modulus of elasticity of the material, I is the moment of inertia of the cross-section about the neutral axis, and w(x) is the distributed transverse load per unit length (positive downward gives positive deflection downward in the usual convention).

Successively integrating this fourth-order equation introduces constants of integration that are fixed by boundary and continuity conditions:

- d⁴v/dx⁴ × EI = w → shear V (after one integration)
- d³v/dx³ × EI = −V → moment M (after two integrations, depending on sign convention)
- d²v/dx² × EI = M → slope θ = dv/dx (three integrations)
- v(x) → deflection (four integrations)

In introductory courses we usually skip the direct integration for canonical cases and use tabulated formulas.

## Flexural rigidity EI

The product EI controls how stiff a beam is in bending. It bundles material (E) and geometry (I). Increasing E or I both reduce deflection and curvature for the same applied moment. Two beams with the same EI behave identically in bending, even if one is steel and one is aluminum — provided neither yields.

## Classic deflection formulas

These should be memorized or instantly recognizable; they are the most-used cases in introductory work.

**Simply supported beam, uniformly distributed load w over length L:**

    δ_max (midspan) = 5 · w · L⁴ / (384 · E · I)

**Simply supported beam, point load P at midspan:**

    δ_max (midspan) = P · L³ / (48 · E · I)

**Cantilever beam, point load P at the tip:**

    δ_max (tip) = P · L³ / (3 · E · I)

**Cantilever beam, uniformly distributed load w:**

    δ_max (tip) = w · L⁴ / (8 · E · I)

**Fixed–fixed beam, uniformly distributed load w:**

    δ_max (midspan) = w · L⁴ / (384 · E · I)

(Note that a fixed–fixed beam has 1/5 the deflection of a simply supported beam under the same UDL, because the moment is redistributed to the supports.)

## How span length and stiffness scale

For a UDL, deflection scales as L⁴. Doubling the span multiplies deflection by 2⁴ = 16. Conversely, increasing the section's I by a factor f reduces deflection by 1/f. This asymmetry is why doubling span is much more costly than doubling stiffness, and why "deepening the section" (which raises I cubically with h) is the most effective way to control deflection.

For a point load the dependence is L³, still strongly span-dominated.

## Superposition

Within the linear-elastic, small-deflection regime, deflections from multiple load cases add linearly. A beam with both a UDL and a midspan point load has total midspan deflection equal to the sum of the deflections each load would cause individually. This makes complicated load patterns tractable by summing tabulated cases — provided the beam itself does not change between cases.

## Serviceability limits

Even if a beam is strong enough not to fail, excessive deflection is a serviceability problem: it cracks ceilings, opens visible gaps, and feels alarming underfoot. Typical code limits are L/360 for floors under live load and L/240 under total load, but the values vary by occupancy and finish. Deflection often governs design for long spans even when stress is well within limits.

## Common pitfalls

- Confusing L⁴ and L³ dependence. UDL gives L⁴; concentrated load gives L³.
- Believing doubling I quadruples or eliminates deflection. It exactly halves it (linear in 1/I).
- Forgetting EI is the *product* — using E without I (or vice versa) is dimensionally wrong.
- Applying simply supported formulas to cantilevers or vice versa. Boundary conditions matter enormously.
- Computing deflection from σ. Stress and deflection are independent calculations; one does not give the other.
