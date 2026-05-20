---
topic: Static Equilibrium
source: Course reference notes — Introduction to Structural Engineering
---

## Newton's laws applied to rigid bodies

A structural member at rest is governed by Newton's first law: the resultant of all external forces and moments acting on it must vanish. In static analysis we never accelerate the body, so the time-derivative terms in Newton's second law are zero. The remaining algebraic conditions are called the *equations of static equilibrium*.

For a rigid body in three-dimensional space there are six independent equilibrium equations: three force equations (one per Cartesian axis) and three moment equations (one per axis). For a planar (two-dimensional) problem — the usual setting in an introductory course — there are exactly three independent equations:

- Sum of forces in the x-direction: ΣFx = 0
- Sum of forces in the y-direction: ΣFy = 0
- Sum of moments about any single point: ΣM = 0

The number three corresponds to the three planar degrees of freedom of a rigid body: translation along x, translation along y, and rotation about the out-of-plane (z) axis.

## Why moment equilibrium holds about ANY point

Once force equilibrium is satisfied (ΣF = 0), the resultant force is zero. A force-free system has the same moment about every point in space, so if the moment vanishes about one point it vanishes about all of them. This is why textbooks let you "take moments about any convenient point" — usually the point that eliminates the most unknowns, such as a support.

## Free-body diagrams (FBDs)

A free-body diagram isolates a single body, replaces all external interactions with their equivalent forces and moments, and labels every unknown. A correct FBD includes:

- the weight (if relevant) at the centroid,
- applied loads with their points of application,
- all support reactions in their proper directions,
- internal forces at any cut you choose to expose them.

A common student error is to draw a load *and* its reaction at the same point as if they were two separate things. They are: the load acts on the body, the reaction is the body's interaction with the support and acts in the opposite direction.

## Determinacy

A planar structure is *statically determinate* when the number of independent equilibrium equations equals the number of unknown reactions and internal forces. Specifically, for a single rigid body in 2D there are three equations, so up to three unknown reactions can be solved by statics alone. With more unknowns the structure is *statically indeterminate* and requires compatibility (deformation) equations in addition.

For trusses the determinacy condition is `2j = m + r`, where j is the number of joints, m the number of members, and r the number of reaction components. For frames a similar count is used but each rigid member contributes three equations.

## Worked example: simply supported beam, point load at midspan

Consider a beam of length L with a pin at the left end (A) and a roller at the right end (B). A vertical point load P acts downward at the midspan, x = L/2.

Unknowns: horizontal reaction Ax, vertical reaction Ay, vertical reaction By. Three unknowns, three equations — determinate.

Apply the equations:

- ΣFx = 0 → Ax = 0 (no horizontal loads)
- ΣM about A = 0 → By · L − P · (L/2) = 0 → By = P/2
- ΣFy = 0 → Ay + By − P = 0 → Ay = P − P/2 = P/2

The vertical reactions are equal by symmetry, each carrying half the load. Whenever your problem has geometric and load symmetry, use it to sanity-check the algebra.

## Common pitfalls

- Forgetting that a roller resists translation only normal to its rolling surface — it does not resist horizontal force.
- Drawing the reaction in an assumed direction and then forgetting to interpret a negative answer as "actually points the other way."
- Trying to "balance moments" intuitively without writing the equation; signs of clockwise versus counterclockwise must be consistent.
- Confusing equilibrium (an external condition on the whole body) with internal stress equilibrium at a section (a different set of equations relating internal force resultants).
