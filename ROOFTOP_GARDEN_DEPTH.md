# Rooftop garden depth (plan/simulation)

Grand queue increment 512, v3.2201.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `rooftop_garden_depth_work` and `rooftop_garden_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_rooftop_garden_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real rooftop garden system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never decide structural safety, repair waterproofing or electrics, or work at height.

CLI: `automation-toolkit rooftop-garden-depth`. Example: `examples/rooftop_garden_depth_demo.py`.

Scenarios:
- Rooftop garden Intake Labels (rooftop_garden_depth_work)
- Rooftop garden Wayfinding Labels (rooftop_garden_depth_work)
- Rooftop garden Queue Labels (rooftop_garden_depth_work)
- Rooftop garden Stock Labels (rooftop_garden_depth_work)
- Rooftop garden Accessibility Labels (rooftop_garden_depth_work)
- Rooftop garden Activity Labels (rooftop_garden_depth_work)
- Rooftop garden Maintenance Labels (rooftop_garden_depth_admin)
- Rooftop garden Lost Property Labels (rooftop_garden_depth_admin)
- Rooftop garden Incident Labels (rooftop_garden_depth_admin)
- Rooftop garden Event Labels (rooftop_garden_depth_admin)
- Rooftop garden Volunteer Labels (rooftop_garden_depth_admin)
- Rooftop garden Handover Labels (rooftop_garden_depth_admin)
