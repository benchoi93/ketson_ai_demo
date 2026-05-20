---
topic: Factor of Safety
source: Course reference notes — Introduction to Structural Engineering
---

## Definition

The *factor of safety* (FS, or FoS) for a structural member is the ratio of a quantity at failure to the corresponding quantity at the design (working) condition:

    FS = (capacity at failure) / (demand at working condition)

The "quantity" can be stress, load, moment, deflection, or any other measure relevant to the limit state being checked. The most common version uses stress:

    FS = σ_failure / σ_working

where σ_failure is typically the yield stress (for ductile materials), the ultimate stress (for brittle materials), or a buckling stress (for stability-controlled members).

A factor of safety greater than 1 means the member could withstand a stress FS times higher than the one it actually experiences under design loads before failing. FS < 1 means the member is overloaded.

## Worked numerical example

A steel rod has a yield stress σ_y = 250 MPa. Under the design load, its working stress is σ_w = 100 MPa. The factor of safety against yielding is

    FS = 250 / 100 = 2.5

This means the working load could increase by a factor of 2.5 before the rod yields, all else equal.

## Why FS > 1

Engineers never design at FS = 1 (the failure boundary). The factor of safety is a margin that absorbs the many uncertainties unavoidable in real-world structures:

- **Material variability**: a "250 MPa yield" steel actually has a distribution of yield stresses; a few percent of samples fall below the nominal value.
- **Fabrication tolerances**: actual section dimensions differ from drawing values; welds vary in quality; rivets and bolts have hole-to-bolt slop.
- **Load uncertainty**: the dead load is known well, but live, wind, snow, and seismic loads are statistical. Codes specify nominal "design" values, but the actual peak load over a structure's lifetime is uncertain.
- **Analytical idealization**: every model omits something — connection flexibility, residual stresses, member crookedness, 3D effects. The analysis cannot be more accurate than the model.
- **Consequences of failure**: a primary load-carrying column in a hospital warrants a larger margin than a secondary purlin in a storage shed.

Typical FS values range from about 1.5 to 3 for ductile materials under static loads, 3 to 5 for brittle materials, and higher (5 to 10) for situations involving impact, fatigue, or critical safety. Aerospace structures often run lower FS than civil structures because weight is more constrained and material certification more thorough.

## ASD vs LRFD: two philosophies of safety

Modern design codes use one of two frameworks:

### Allowable Stress Design (ASD), a.k.a. Working Stress Design

A single global factor of safety divides the failure stress, and the resulting *allowable stress* must not be exceeded under the unfactored service load:

    σ_working ≤ σ_failure / FS

ASD is simple to apply and conceptually intuitive, but it cannot distinguish between load types whose uncertainty differs (dead load is well-known; live load is much more uncertain).

### Load and Resistance Factor Design (LRFD), a.k.a. Limit States Design

Different *load factors* (γ) are applied to different load types (dead, live, wind, etc.), and a *resistance factor* (φ ≤ 1) is applied to the nominal capacity:

    Σ γᵢ · Qᵢ ≤ φ · Rₙ

This places the uncertainty allowance where it belongs: on the side whose magnitude is uncertain. LRFD is the modern standard in U.S. steel and concrete codes, calibrated so that resulting designs have a target probability of failure (often about 1 in 10⁴ or 10⁵ per year for ordinary structures).

The two frameworks are calibrated to produce similar designs for typical cases, but LRFD can be more economical when one load type dominates the uncertainty (e.g., for wind-controlled designs).

## Common pitfalls

- Computing FS as σ_working / σ_yield (the reciprocal). FS must be ≥ 1 to mean "safe."
- Claiming FS = 1 is acceptable. That is the failure boundary itself.
- Comparing FS values across different codes or load combinations without checking what failure stress and what load case is being used.
- Confusing factor of safety with the load factor (γ) or resistance factor (φ) in LRFD. They are not the same and not directly interchangeable.
- Forgetting that the relevant FS is the smallest one across all limit states (yielding, buckling, deflection, fatigue, connection). A member can have a fine FS against yielding but fail by buckling.
