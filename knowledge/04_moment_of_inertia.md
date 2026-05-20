---
topic: Moment of Inertia
source: Course reference notes — Introduction to Structural Engineering
---

## Definition

The *area moment of inertia* (also called the second moment of area) of a cross-section about an axis is

    I = ∫ y² dA

where y is the perpendicular distance from the axis to the area element dA. Units are length to the fourth power (mm⁴, in⁴). Unlike mass moment of inertia, no mass enters — only geometry. The integral weights area by the *square* of its distance from the bending axis, which is why area farther from the axis contributes disproportionately to I.

For bending of a beam, the I that appears in σ = M·c/I and δ ∝ 1/(EI) is the moment of inertia about the *neutral axis*, which for symmetric homogeneous sections coincides with the centroidal axis perpendicular to the loading plane.

## Common closed-form values

For a rectangle of width b and height h, with the bending axis horizontal through the centroid:

    I = b · h³ / 12

For a circle of radius r:

    I = π · r⁴ / 4   (about any diameter)

For a hollow circular tube of outer radius r₀ and inner radius rᵢ:

    I = π · (r₀⁴ − rᵢ⁴) / 4

For a solid square of side a, I = a⁴ / 12 about any centroidal axis parallel to a side. For I-beams, channels, and other rolled shapes, I is tabulated in steel-shape manuals (AISC, Eurocode).

## Why h³ matters: the depth effect

For a rectangle, doubling the width b doubles I, but doubling the height h multiplies I by eight (2³). This cubic dependence is the central reason structural members are oriented "tall" rather than "flat": a 2×10 joist oriented with the 10-inch dimension vertical is 25× stiffer in bending than the same joist laid flat (10·2³ vs 2·10³).

Practically, this is why floor joists are rectangles standing on edge, why I-beams concentrate material at the top and bottom flanges (far from the neutral axis), and why hollow tubes resist bending well despite having less material than solid bars.

## Parallel axis theorem

The moment of inertia about a non-centroidal axis parallel to a centroidal axis can be computed by

    I = Ī + A · d²

where Ī is the moment of inertia about the centroidal axis, A is the area of the shape, and d is the perpendicular distance between the two axes. This is the workhorse for built-up sections: compute Ī for each piece about its own centroid, then shift to the composite centroid using A·d², and sum.

Example: a flanged section consisting of a 200 mm wide × 20 mm thick plate sitting on top of a 20 mm × 200 mm rectangle (a T-section). Find the composite centroid first, then apply the parallel-axis theorem to each piece. The flange contributes mostly through its A·d² term, because the flange's own Ī about its centroidal axis is small.

## Section modulus

The combination S = I / c, where c is the distance from the neutral axis to the extreme fiber, is called the section modulus. It collapses the geometry that governs maximum bending stress into a single number:

    σ_max = M / S

This is convenient for design: given a required moment capacity and an allowable stress, the required S sets the section size, and S values are tabulated for rolled shapes.

## Polar moment of inertia

For torsion of circular shafts the relevant geometric quantity is the *polar* moment of inertia

    J = ∫ ρ² dA

where ρ is the radial distance from the centroidal axis along the shaft. For a solid circle J = π·r⁴/2; for a hollow tube J = π·(r₀⁴ − rᵢ⁴)/2. The shear stress in a circular shaft under torsion T is τ = T·ρ / J. Note J relates to torsion, while Iₓ and Iᵧ relate to bending about the respective transverse axes; do not interchange them.

## Common pitfalls

- Using I about an edge of the shape (I_edge = b·h³/3 for a rectangle) when you wanted I about the centroidal axis (I_c = b·h³/12). Off by a factor of 4.
- Forgetting the A·d² term in the parallel-axis theorem.
- Mistaking area moment of inertia (used in beam bending, m⁴) for mass moment of inertia (used in rigid-body dynamics, kg·m²). Same name, different quantities, different units.
- Computing I about the loading axis rather than the *bending* axis (the neutral axis). They are perpendicular.
