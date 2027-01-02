# Chalk grassland reserve depth (plan/simulation)

Grand queue increment 493, v3.2182.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `chalk_grassland_reserve_depth_work` and `chalk_grassland_reserve_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_chalk_grassland_reserve_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real chalk grassland reserve system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never pick wildflowers, disturb butterflies, graze animals or spray chemicals.

CLI: `automation-toolkit chalk-grassland-reserve-depth`. Example: `examples/chalk_grassland_reserve_depth_demo.py`.

Scenarios:
- Chalk grassland reserve Intake Labels (chalk_grassland_reserve_depth_work)
- Chalk grassland reserve Wayfinding Labels (chalk_grassland_reserve_depth_work)
- Chalk grassland reserve Queue Labels (chalk_grassland_reserve_depth_work)
- Chalk grassland reserve Stock Labels (chalk_grassland_reserve_depth_work)
- Chalk grassland reserve Accessibility Labels (chalk_grassland_reserve_depth_work)
- Chalk grassland reserve Activity Labels (chalk_grassland_reserve_depth_work)
- Chalk grassland reserve Maintenance Labels (chalk_grassland_reserve_depth_admin)
- Chalk grassland reserve Lost Property Labels (chalk_grassland_reserve_depth_admin)
- Chalk grassland reserve Incident Labels (chalk_grassland_reserve_depth_admin)
- Chalk grassland reserve Event Labels (chalk_grassland_reserve_depth_admin)
- Chalk grassland reserve Volunteer Labels (chalk_grassland_reserve_depth_admin)
- Chalk grassland reserve Handover Labels (chalk_grassland_reserve_depth_admin)
