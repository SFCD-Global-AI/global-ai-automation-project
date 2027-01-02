# Otter sanctuary visitor depth (plan/simulation)

Grand queue increment 477, v3.2166.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `otter_sanctuary_visitor_depth_work` and `otter_sanctuary_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_otter_sanctuary_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real otter sanctuary visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never handle or feed otters or enter enclosures.

CLI: `automation-toolkit otter-sanctuary-visitor-depth`. Example: `examples/otter_sanctuary_visitor_depth_demo.py`.

Scenarios:
- Otter sanctuary visitor Intake Labels (otter_sanctuary_visitor_depth_work)
- Otter sanctuary visitor Wayfinding Labels (otter_sanctuary_visitor_depth_work)
- Otter sanctuary visitor Queue Labels (otter_sanctuary_visitor_depth_work)
- Otter sanctuary visitor Stock Labels (otter_sanctuary_visitor_depth_work)
- Otter sanctuary visitor Accessibility Labels (otter_sanctuary_visitor_depth_work)
- Otter sanctuary visitor Activity Labels (otter_sanctuary_visitor_depth_work)
- Otter sanctuary visitor Maintenance Labels (otter_sanctuary_visitor_depth_admin)
- Otter sanctuary visitor Lost Property Labels (otter_sanctuary_visitor_depth_admin)
- Otter sanctuary visitor Incident Labels (otter_sanctuary_visitor_depth_admin)
- Otter sanctuary visitor Event Labels (otter_sanctuary_visitor_depth_admin)
- Otter sanctuary visitor Volunteer Labels (otter_sanctuary_visitor_depth_admin)
- Otter sanctuary visitor Handover Labels (otter_sanctuary_visitor_depth_admin)
