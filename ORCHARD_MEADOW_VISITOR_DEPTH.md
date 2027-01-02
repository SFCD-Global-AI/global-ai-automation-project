# Orchard meadow visitor depth (plan/simulation)

Grand queue increment 496, v3.2185.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `orchard_meadow_visitor_depth_work` and `orchard_meadow_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_orchard_meadow_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real orchard meadow visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never pick fruit without permission, prune trees, spray chemicals or disturb pollinators.

CLI: `automation-toolkit orchard-meadow-visitor-depth`. Example: `examples/orchard_meadow_visitor_depth_demo.py`.

Scenarios:
- Orchard meadow visitor Intake Labels (orchard_meadow_visitor_depth_work)
- Orchard meadow visitor Wayfinding Labels (orchard_meadow_visitor_depth_work)
- Orchard meadow visitor Queue Labels (orchard_meadow_visitor_depth_work)
- Orchard meadow visitor Stock Labels (orchard_meadow_visitor_depth_work)
- Orchard meadow visitor Accessibility Labels (orchard_meadow_visitor_depth_work)
- Orchard meadow visitor Activity Labels (orchard_meadow_visitor_depth_work)
- Orchard meadow visitor Maintenance Labels (orchard_meadow_visitor_depth_admin)
- Orchard meadow visitor Lost Property Labels (orchard_meadow_visitor_depth_admin)
- Orchard meadow visitor Incident Labels (orchard_meadow_visitor_depth_admin)
- Orchard meadow visitor Event Labels (orchard_meadow_visitor_depth_admin)
- Orchard meadow visitor Volunteer Labels (orchard_meadow_visitor_depth_admin)
- Orchard meadow visitor Handover Labels (orchard_meadow_visitor_depth_admin)
