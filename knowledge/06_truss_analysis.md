---
topic: Truss Analysis — Method of Joints
source: Course reference notes — Introduction to Structural Engineering
---

## What an ideal truss is

A truss is a structure of straight slender members connected at their ends to form a triangulated framework. The *ideal* truss model rests on four assumptions:

1. Members are straight and connected by frictionless pins at their endpoints (joints).
2. Loads and reactions are applied only at the joints, never along a member's length.
3. The self-weight of each member is either neglected or lumped at its end joints.
4. Each member has negligible bending stiffness compared to its axial stiffness.

Under these assumptions every member is a *two-force member*: equilibrium requires that the forces on its two ends be equal in magnitude, opposite in direction, and collinear along the member's axis. The internal force in each member is therefore purely axial — either tension (member pulls on the joints, drawn pointing away from each joint) or compression (member pushes on the joints, drawn pointing toward each joint).

## Determinacy of a planar truss

Let j = number of joints, m = number of members, r = number of reaction components. A 2D truss is statically determinate and stable when

    m + r = 2 · j

(2j because each joint contributes two equilibrium equations.) If m + r > 2j the truss is internally indeterminate; if m + r < 2j it is a mechanism and cannot stand.

## Method of joints

At each joint, the member forces and any applied loads or reactions must satisfy 2D force equilibrium. Because the joint is a point, all forces are concurrent and the moment equation is automatically satisfied — only ΣFx = 0 and ΣFy = 0 are non-trivial.

Procedure:

1. Solve the overall truss equilibrium for the support reactions (treat the whole truss as a rigid body and apply ΣFx, ΣFy, ΣM).
2. Identify a joint with at most two unknown member forces.
3. Draw a joint FBD, decompose member forces into x and y components using the geometry, and write ΣFx = 0, ΣFy = 0.
4. Solve, then move to the next joint where now at most two unknowns remain.
5. Continue until every member force is known.

A convention that prevents sign errors: assume every unknown member force is in tension (pointing away from the joint). If the answer comes out negative, the member is actually in compression.

## Method of sections

When you need only a few specific member forces, the method of sections is faster than the method of joints. Cut the truss with an imaginary plane that crosses no more than three members of unknown force, take either side as a free body, and apply the three planar equilibrium equations to solve directly for the three unknowns. Taking moments about a joint that two of the cut members pass through eliminates them from the moment equation and isolates the third.

## Zero-force members

A member can be identified as zero-force without any computation in two common configurations:

- **Two-member joint with no external load and no reaction**: both members must be zero-force.
- **Three-member joint, two of which are collinear, with no external load**: the third (non-collinear) member is zero-force; the two collinear ones carry equal and opposite forces.

Zero-force members are not useless — they provide bracing against buckling and stabilize the truss geometry — but for the purpose of analyzing the load case in question, they carry no axial force.

## Worked example: simple Pratt truss panel

A two-member joint at the tip of a triangular Pratt truss, with one member horizontal and one inclined at 30° to the horizontal, carrying a downward 10 kN load:

- ΣFy = 0: F_inclined · sin(30°) − 10 = 0 → F_inclined = 20 kN (tension if drawn pulling away).
- ΣFx = 0: F_horizontal + F_inclined · cos(30°) = 0 → F_horizontal = −20 · cos(30°) = −17.3 kN.

The negative sign on F_horizontal means our tension assumption was wrong: the horizontal member is in compression at 17.3 kN.

## Common pitfalls

- Forgetting that loads must be applied at joints in the ideal model. A load applied mid-member would induce bending and violate the two-force-member assumption.
- Believing truss members can carry shear or bending moment. They cannot, by construction.
- Picking the wrong starting joint — one with three or more unknowns. Always look for a two-unknown joint.
- Confusing tension and compression sign conventions between method of joints (forces drawn at the joint) and method of sections (forces drawn at the cut). Both are valid; keep one and be consistent.
- Using three equilibrium equations at a joint. Only two are independent because forces are concurrent.
