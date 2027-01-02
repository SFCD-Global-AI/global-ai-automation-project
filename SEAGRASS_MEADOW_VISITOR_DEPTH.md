# Seagrass meadow visitor depth (plan/simulation)

Grand queue increment 483, v3.2172.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `seagrass_meadow_visitor_depth_work` and `seagrass_meadow_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_seagrass_meadow_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real seagrass meadow visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never anchor on seagrass, harvest plants, disturb fauna or enter restricted water.

CLI: `automation-toolkit seagrass-meadow-visitor-depth`. Example: `examples/seagrass_meadow_visitor_depth_demo.py`.

Scenarios:
- Seagrass meadow visitor Intake Labels (seagrass_meadow_visitor_depth_work)
- Seagrass meadow visitor Wayfinding Labels (seagrass_meadow_visitor_depth_work)
- Seagrass meadow visitor Queue Labels (seagrass_meadow_visitor_depth_work)
- Seagrass meadow visitor Stock Labels (seagrass_meadow_visitor_depth_work)
- Seagrass meadow visitor Accessibility Labels (seagrass_meadow_visitor_depth_work)
- Seagrass meadow visitor Activity Labels (seagrass_meadow_visitor_depth_work)
- Seagrass meadow visitor Maintenance Labels (seagrass_meadow_visitor_depth_admin)
- Seagrass meadow visitor Lost Property Labels (seagrass_meadow_visitor_depth_admin)
- Seagrass meadow visitor Incident Labels (seagrass_meadow_visitor_depth_admin)
- Seagrass meadow visitor Event Labels (seagrass_meadow_visitor_depth_admin)
- Seagrass meadow visitor Volunteer Labels (seagrass_meadow_visitor_depth_admin)
- Seagrass meadow visitor Handover Labels (seagrass_meadow_visitor_depth_admin)
