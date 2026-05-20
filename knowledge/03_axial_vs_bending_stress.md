---
topic: Axial vs. Bending Stress
source: Course reference notes — Introduction to Structural Engineering
---

## Internal stress resultants

When you cut a structural member with an imaginary plane, the material on one side exerts internal forces on the material on the other. We summarize these distributed internal stresses by their resultants at the centroid of the cross-section:

- **Axial force N**: the component normal to the cut.
- **Shear force V**: the component tangent to the cut.
- **Bending moment M**: the couple about the axis perpendicular to the loading plane.
- **Torsion T** (in 3D): the couple about the member's longitudinal axis.

The *type* of stress that dominates a member depends on which resultant is non-zero. Axial dominance gives uniform normal stress; bending dominance gives a linearly varying normal stress.

## Axial stress: σ = P / A

When a load P passes through the centroid of the cross-section and acts along the member's longitudinal axis, the resulting normal stress is uniformly distributed across the section:

    σ = P / A

where A is the cross-sectional area. Sign convention: tensile σ is positive, compressive negative. This formula assumes:

- the load truly passes through the centroid (no eccentricity),
- the material is in the linear-elastic range,
- we are far from points of load application (Saint-Venant's principle), so end effects have died out.

Failure modes governed by axial stress include yielding (when |σ| reaches the yield stress), fracture, and — for compression in slender members — *buckling*, which is a stability failure governed by a separate criterion (see Euler buckling).

## Bending stress: σ = M·c / I

When a transverse load produces an internal bending moment M at a section, the resulting normal stress varies linearly across the depth of the section:

    σ(y) = M · y / I

where y is the distance from the neutral axis (which passes through the centroid for symmetric homogeneous sections) and I is the second moment of area (moment of inertia) about that axis. The maximum magnitude occurs at the extreme fiber, y = c:

    σ_max = M · c / I

The combination I/c is so common it gets its own name, the *section modulus*: S = I/c. In terms of S, σ_max = M / S. Stronger bending sections have larger S.

The flexure formula assumes: plane sections remain plane and perpendicular to the neutral axis (Euler–Bernoulli kinematics), the material is linear-elastic, the cross-section is symmetric about the loading plane (otherwise unsymmetric bending applies), and the beam is long compared to its depth.

## Where is the neutral axis?

For a homogeneous, symmetric cross-section in pure bending, the neutral axis passes through the *centroid* of the section. This is a consequence of equilibrium: the resultant axial force at the section is zero in pure bending, so the integral of σ · dA over the cross-section vanishes, which forces the neutral axis through the centroid.

For unsymmetric or composite sections (steel-reinforced concrete, sandwich beams), the neutral axis location must be computed from a transformed-section analysis. It does not necessarily pass through the geometric centroid.

## Combined loading

When both axial force and bending moment act simultaneously (an eccentric column, a beam-column), the two normal-stress contributions superpose linearly in the elastic range:

    σ(y) = N / A + M · y / I

This produces a linearly varying stress that does not pass through zero at the centroid. The neutral axis (locus of σ = 0) shifts away from the centroid by an amount proportional to N / M.

## Worked example: cantilever with tip load

A cantilever beam of length L with a downward point load P at the tip has:

- Internal shear V = P everywhere (constant along the span).
- Internal moment M(x) = P·(L − x), maximum |M_max| = P·L at the fixed end.

For a rectangular cross-section b × h, I = b·h³/12 and c = h/2, so

    σ_max = (P·L) · (h/2) / (b·h³/12) = 6·P·L / (b·h²)

at the top or bottom fiber of the fixed-end section. This is where the beam fails first.

## Common pitfalls

- Using σ = P/A when bending dominates, missing a factor of c/I in magnitude.
- Forgetting that bending stress is signed: one fiber is in tension while the opposite is in compression.
- Picking the wrong I — you must use the moment of inertia about the *neutral axis* of bending, which is the axis perpendicular to the load plane.
- Confusing σ (normal stress) with τ (shear stress); they have the same units but different formulas and locations of maximum.
