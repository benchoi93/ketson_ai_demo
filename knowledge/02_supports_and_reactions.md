---
topic: Supports and Reactions
source: Course reference notes — Introduction to Structural Engineering
---

## What a support does

A support is an idealization of a real-world physical connection — a bolt pattern, a bearing pad, a pin and clevis — that restrains some of the body's degrees of freedom. For each restrained degree of freedom the support exerts a *reaction* on the body. Reactions are unknown forces (or moments) that we solve for using the equilibrium equations.

In 2D a rigid body has three degrees of freedom: horizontal translation (u), vertical translation (v), and rotation (θ). A support's character is fully described by which of {u, v, θ} it restrains.

## Catalogue of 2D supports

### Roller (or link)
Restrains translation only in the direction perpendicular to the rolling surface. Provides one reaction component (typically a normal force). Allows the other in-plane translation and rotation. Examples: a bridge bearing that allows thermal expansion, a smooth pin-in-slot.

### Pin (hinge)
Restrains both in-plane translations (u and v) but permits rotation. Provides two reaction components: a horizontal force and a vertical force. No moment reaction. Examples: a clevis-and-pin connection, a structural hinge in an arch, a base plate intended to act as a hinge.

### Fixed (clamped)
Restrains all three planar degrees of freedom: u, v, and θ. Provides three reaction components: horizontal force, vertical force, and a couple (moment). Examples: a cantilever's wall connection, a column base welded with full-penetration welds and stiffeners, a beam embedded in a concrete wall.

### Guided (slider) and other special supports
A guided support restrains rotation and translation in one direction but permits translation in the other. It provides one force perpendicular to the slide and one moment, but no force along the slide direction. These show up less often in introductory courses but are useful for thermal-expansion problems.

## Reaction-component summary

| Support  | u-restrained | v-restrained | θ-restrained | # reactions |
|----------|:-:|:-:|:-:|:-:|
| Roller   | – | ✓ | – | 1 |
| Pin      | ✓ | ✓ | – | 2 |
| Fixed    | ✓ | ✓ | ✓ | 3 |
| Guided   | varies | varies | ✓ | 2 |

(The roller row assumes a vertical-only roller; rollers oriented along inclined surfaces restrain the normal direction instead.)

## How to count for determinacy

Count the total reaction components across all supports. For a single rigid body in 2D:

- 3 reactions, 3 equations → statically determinate, internally stable
- > 3 reactions → externally indeterminate (need compatibility)
- < 3 reactions → externally unstable (a mechanism)

A simply supported beam (pin + roller) has 2 + 1 = 3 reactions → determinate. A propped cantilever (fixed + roller) has 3 + 1 = 4 reactions → indeterminate to the first degree. A cantilever (fixed only) has 3 reactions → determinate.

## Real-world idealization caveats

Real connections rarely match the idealization perfectly. A "pin" base plate has some rotational stiffness; a "fixed" weld will yield under enough load and behave like a hinge near failure. Engineers choose the idealization that produces a conservative design for the limit state being checked. In an introductory course we accept the textbook idealizations as given.

## Common pitfalls

- Believing a pin resists rotation. It does not — that is what makes it a pin.
- Assuming a roller always has its reaction vertical. The reaction is perpendicular to the rolling surface, which may be inclined.
- Forgetting the moment reaction at a fixed support. A fixed base plate must resist the moment the column wants to apply; that moment shows up in your equilibrium equations.
- Counting a single physical pin as two reactions when it connects only one body to the ground (it is two — Hx and Vy) versus connecting two bodies (where it transmits internal forces, not external reactions).
