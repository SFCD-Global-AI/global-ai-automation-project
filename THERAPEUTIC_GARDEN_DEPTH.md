# Therapeutic garden depth (plan/simulation)

Grand queue increment 511, v3.2200.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `therapeutic_garden_depth_work` and `therapeutic_garden_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_therapeutic_garden_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real therapeutic garden system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never prescribe therapy, diagnose, medicate or collect health data.

CLI: `automation-toolkit therapeutic-garden-depth`. Example: `examples/therapeutic_garden_depth_demo.py`.

Scenarios:
- Therapeutic garden Intake Labels (therapeutic_garden_depth_work)
- Therapeutic garden Wayfinding Labels (therapeutic_garden_depth_work)
- Therapeutic garden Queue Labels (therapeutic_garden_depth_work)
- Therapeutic garden Stock Labels (therapeutic_garden_depth_work)
- Therapeutic garden Accessibility Labels (therapeutic_garden_depth_work)
- Therapeutic garden Activity Labels (therapeutic_garden_depth_work)
- Therapeutic garden Maintenance Labels (therapeutic_garden_depth_admin)
- Therapeutic garden Lost Property Labels (therapeutic_garden_depth_admin)
- Therapeutic garden Incident Labels (therapeutic_garden_depth_admin)
- Therapeutic garden Event Labels (therapeutic_garden_depth_admin)
- Therapeutic garden Volunteer Labels (therapeutic_garden_depth_admin)
- Therapeutic garden Handover Labels (therapeutic_garden_depth_admin)
