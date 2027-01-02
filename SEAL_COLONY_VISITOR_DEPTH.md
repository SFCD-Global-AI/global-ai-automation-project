# Seal colony visitor depth (plan/simulation)

Grand queue increment 478, v3.2167.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `seal_colony_visitor_depth_work` and `seal_colony_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_seal_colony_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real seal colony visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never approach seals, enter pupping areas or feed wildlife.

CLI: `automation-toolkit seal-colony-visitor-depth`. Example: `examples/seal_colony_visitor_depth_demo.py`.

Scenarios:
- Seal colony visitor Intake Labels (seal_colony_visitor_depth_work)
- Seal colony visitor Wayfinding Labels (seal_colony_visitor_depth_work)
- Seal colony visitor Queue Labels (seal_colony_visitor_depth_work)
- Seal colony visitor Stock Labels (seal_colony_visitor_depth_work)
- Seal colony visitor Accessibility Labels (seal_colony_visitor_depth_work)
- Seal colony visitor Activity Labels (seal_colony_visitor_depth_work)
- Seal colony visitor Maintenance Labels (seal_colony_visitor_depth_admin)
- Seal colony visitor Lost Property Labels (seal_colony_visitor_depth_admin)
- Seal colony visitor Incident Labels (seal_colony_visitor_depth_admin)
- Seal colony visitor Event Labels (seal_colony_visitor_depth_admin)
- Seal colony visitor Volunteer Labels (seal_colony_visitor_depth_admin)
- Seal colony visitor Handover Labels (seal_colony_visitor_depth_admin)
