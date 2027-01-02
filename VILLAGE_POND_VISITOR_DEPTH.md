# Village pond visitor depth (plan/simulation)

Grand queue increment 497, v3.2186.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `village_pond_visitor_depth_work` and `village_pond_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_village_pond_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real village pond visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never feed wildlife, enter water, remove plants or release animals.

CLI: `automation-toolkit village-pond-visitor-depth`. Example: `examples/village_pond_visitor_depth_demo.py`.

Scenarios:
- Village pond visitor Intake Labels (village_pond_visitor_depth_work)
- Village pond visitor Wayfinding Labels (village_pond_visitor_depth_work)
- Village pond visitor Queue Labels (village_pond_visitor_depth_work)
- Village pond visitor Stock Labels (village_pond_visitor_depth_work)
- Village pond visitor Accessibility Labels (village_pond_visitor_depth_work)
- Village pond visitor Activity Labels (village_pond_visitor_depth_work)
- Village pond visitor Maintenance Labels (village_pond_visitor_depth_admin)
- Village pond visitor Lost Property Labels (village_pond_visitor_depth_admin)
- Village pond visitor Incident Labels (village_pond_visitor_depth_admin)
- Village pond visitor Event Labels (village_pond_visitor_depth_admin)
- Village pond visitor Volunteer Labels (village_pond_visitor_depth_admin)
- Village pond visitor Handover Labels (village_pond_visitor_depth_admin)
