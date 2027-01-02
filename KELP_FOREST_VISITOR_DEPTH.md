# Kelp forest visitor depth (plan/simulation)

Grand queue increment 482, v3.2171.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `kelp_forest_visitor_depth_work` and `kelp_forest_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_kelp_forest_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real kelp forest visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never dive, harvest kelp, disturb marine life or enter restricted water.

CLI: `automation-toolkit kelp-forest-visitor-depth`. Example: `examples/kelp_forest_visitor_depth_demo.py`.

Scenarios:
- Kelp forest visitor Intake Labels (kelp_forest_visitor_depth_work)
- Kelp forest visitor Wayfinding Labels (kelp_forest_visitor_depth_work)
- Kelp forest visitor Queue Labels (kelp_forest_visitor_depth_work)
- Kelp forest visitor Stock Labels (kelp_forest_visitor_depth_work)
- Kelp forest visitor Accessibility Labels (kelp_forest_visitor_depth_work)
- Kelp forest visitor Activity Labels (kelp_forest_visitor_depth_work)
- Kelp forest visitor Maintenance Labels (kelp_forest_visitor_depth_admin)
- Kelp forest visitor Lost Property Labels (kelp_forest_visitor_depth_admin)
- Kelp forest visitor Incident Labels (kelp_forest_visitor_depth_admin)
- Kelp forest visitor Event Labels (kelp_forest_visitor_depth_admin)
- Kelp forest visitor Volunteer Labels (kelp_forest_visitor_depth_admin)
- Kelp forest visitor Handover Labels (kelp_forest_visitor_depth_admin)
