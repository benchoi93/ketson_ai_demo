---
topic: Euler Buckling
source: Course reference notes — Introduction to Structural Engineering
---

## Buckling as a stability failure

When a slender column is loaded in compression, it does not necessarily fail by yielding or crushing. At a critical load — well below the yield load for a slender member — the column suddenly bows sideways and loses load-carrying capacity. This phenomenon is *elastic buckling*. It is a *stability* failure, not a *strength* failure: the stress at the moment of buckling can be far below the material's yield stress.

The distinction matters because buckling capacity depends on geometry (length, cross-section) and stiffness (E), but *not* on strength (yield stress). A higher-strength steel column buckles at the same load as a mild-steel column of identical geometry. Designing against buckling with a "stronger" material is a category error.

## Euler's formula for a pin–pin column

For an idealized, perfectly straight column of length L, pinned at both ends, and loaded axially at the centroid, the smallest load at which a non-trivial buckled shape can be sustained is the *Euler critical load*:

    P_cr = π² · E · I / L²

where E is the modulus of elasticity, I is the smallest moment of inertia of the cross-section (because the column buckles about its weakest axis), and L is the length between supports. The corresponding stress is

    σ_cr = P_cr / A = π² · E / (L / r)²

where r = √(I/A) is the *radius of gyration*. The dimensionless quantity L/r is the *slenderness ratio*. Larger slenderness means lower critical stress.

## Effective length for other end conditions

For end conditions other than pin–pin, Euler's formula is generalized by replacing L with an effective length K·L, where K depends on the boundary conditions:

| End conditions      | K (theoretical) | Notes                    |
|---------------------|:---:|--------------------------|
| Pin – Pin           | 1.0 | The reference case       |
| Fixed – Fixed       | 0.5 | Stiffest configuration   |
| Fixed – Free (cantilever) | 2.0 | Weakest configuration    |
| Fixed – Pin         | 0.7 | Common in framed columns |

Design codes (e.g., AISC) use *recommended* K values somewhat larger than the theoretical values to account for the impossibility of achieving truly fixed conditions in real connections.

The general Euler formula is therefore

    P_cr = π² · E · I / (K · L)²

## What determines the buckling axis

A non-symmetric cross-section has different I about its principal axes. The column buckles about whichever axis gives the *smallest* I, because that produces the smallest critical load. For a rectangle, the column buckles "flatwise" (about the strong axis is *not* what happens — bending about the weak axis is). For wide-flange shapes (I-beams used as columns), the weak-axis I is typically much smaller than the strong-axis I, so wide-flange columns either need bracing along the weak axis or a different shape (e.g., a hollow square tube with equal I in both directions).

## Slenderness ratio and the Euler–Johnson transition

The slenderness ratio L/r partitions columns into three regimes:

- **Long columns**: large L/r → governed by Euler buckling, σ_cr below the proportional limit. Euler's formula applies directly.
- **Intermediate columns**: σ_cr predicted by Euler exceeds the proportional limit, but the column is too slender to fail by pure yielding. Empirical formulas like the *Johnson parabola* are used, which transition between Euler's curve and the yield stress at the lower slenderness.
- **Short columns**: small L/r → fail by yielding or crushing, not buckling.

Design codes provide unified column-strength curves spanning all three regimes.

## Imperfections and the difference between theory and practice

Euler's formula assumes a perfectly straight, perfectly centrally loaded column. Real columns are slightly crooked and the load slightly eccentric. These imperfections cause the column to deflect immediately under any load — there is no abrupt bifurcation. The maximum load real columns can carry is therefore somewhat below P_cr, and is sensitive to the initial out-of-straightness. Code design curves include statistical allowances for these imperfections.

## Common pitfalls

- Confusing buckling with yielding. Buckling depends on E, not on yield strength.
- Using the larger I in the formula. The column buckles about its *weakest* axis, so use the smallest I.
- Forgetting the K factor for non-pin-pin end conditions, or using K = 1 by default.
- Believing that a "stronger" material will improve buckling resistance. Increasing E helps; increasing yield stress does not (until you exit the long-column regime).
- Applying Euler's formula to short, stocky members where yielding dominates. Always check the slenderness ratio.
