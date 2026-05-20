---
topic: Stress vs. Strain
source: Course reference notes — Introduction to Structural Engineering
---

## Stress: internal force per unit area

Stress is the intensity of internal force transmitted across an imagined surface inside a material. For a uniform axial bar in tension carrying force F across cross-section of area A,

    σ = F / A

with units of force per area: pascal (Pa = N/m²), kilopascal (kPa), megapascal (MPa = N/mm²), or pounds per square inch (psi). For engineering materials, stresses are commonly in the MPa to GPa range.

Stress is a *tensor* in general (it has direction, surface orientation, and magnitude), but in elementary problems we work with its scalar components: *normal stress* σ (perpendicular to the surface, with tension positive and compression negative) and *shear stress* τ (parallel to the surface).

Engineering stress is computed from the original (undeformed) cross-section: σ = F / A₀. *True stress* uses the current cross-section, which differs significantly only after large plastic strains. Introductory problems use engineering stress unless stated otherwise.

## Strain: change in length per unit length

Strain is a dimensionless measure of deformation. For a bar of original length L₀ stretched to length L₀ + ΔL,

    ε = ΔL / L₀

Strain has no units (it is length over length); values are typically reported in microstrain (10⁻⁶) or as a percentage. Yield strains for metals are on the order of 0.001 to 0.003 (0.1–0.3 %), and ultimate strains range from 1 % for brittle ceramics to 40 % for ductile steel.

Engineering strain uses the original length L₀; *true strain* (logarithmic strain) ε_t = ln(L/L₀) accounts for the running length and matters only at large deformations. Use engineering strain for elementary problems.

Strain is also generally a tensor with normal components (ε) and shear components (γ = engineering shear strain), but introductory problems work with the scalar normal strain along the loading direction.

## Hooke's law: linear elasticity

For most engineering materials, when the strain is small, stress and strain are linearly proportional:

    σ = E · ε

This is *Hooke's law*. The proportionality constant E is the *modulus of elasticity* (also called Young's modulus). It is the slope of the initial linear portion of the stress–strain curve and has units of stress (Pa or psi). Representative values:

| Material              | E              |
|-----------------------|----------------|
| Structural steel      | ≈ 200 GPa      |
| Aluminum alloys       | ≈ 70 GPa       |
| Concrete (normal-weight) | ≈ 25–35 GPa |
| Wood (parallel to grain) | ≈ 10 GPa    |
| Rubber                | ≈ 0.01–0.1 GPa |

Higher E means stiffer (less strain for a given stress), not stronger. Stiffness (E) and strength (σ_y, σ_u) are independent material properties.

## Anatomy of a stress–strain curve

A tensile test on a ductile metal coupon produces a curve with these features, in order of increasing strain:

1. **Linear-elastic region**: σ ∝ ε with slope E. Unloading retraces this line — fully reversible.
2. **Proportional limit**: σ at which the curve first departs from linearity. Beyond this, σ versus ε is still elastic (reversible) but no longer linear.
3. **Elastic limit / yield point**: σ_y, the stress at which permanent plastic deformation begins. For materials without a sharp yield point (most steels do have one; many alloys do not), σ_y is defined by a 0.2 % offset.
4. **Yield plateau and strain hardening**: in mild steel, a flat plateau where strain increases at nearly constant stress, followed by a rising portion where the material strengthens with plastic strain.
5. **Ultimate stress σ_u**: the peak of the curve. Beyond this, the cross-section begins to *neck* and engineering stress drops even though true stress continues to rise.
6. **Fracture**: the specimen breaks. Total elongation at fracture (engineering strain) is one measure of ductility.

Brittle materials (concrete in tension, cast iron, ceramics) have no significant plastic region: they fracture at or near the proportional limit, with little warning.

## Poisson's ratio

When a material is stretched in one direction, it contracts in the perpendicular directions. *Poisson's ratio* ν quantifies this:

    ν = − ε_transverse / ε_axial

For most metals ν ≈ 0.25–0.35; for rubber-like materials ν approaches 0.5 (incompressible limit); for cork ν ≈ 0 (which is why a cork is easy to push into a bottle neck). Cork ν ≈ 0 also means stretching a cork lengthwise does not significantly change its diameter.

The three elastic constants for an isotropic material — E, ν, and G (shear modulus) — are related by G = E / [2(1 + ν)], so only two are independent.

## Common pitfalls

- Calling strain a "force" or a "stress." Strain is dimensionless; it is *not* a force.
- Giving strain units of length. ε = ΔL/L₀ cancels.
- Confusing E with σ_y. E is the slope of the elastic line (stiffness), σ_y is the height at which yielding begins (strength).
- Believing higher-strength materials are also stiffer. Most steels have similar E ≈ 200 GPa regardless of their yield stress (which can vary from 250 to 700 MPa).
- Using engineering stress where true stress is needed (large plastic deformation, necking analysis).
