# Beaver wetland visitor depth (plan/simulation)

Grand queue increment 476, v3.2165.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `beaver_wetland_visitor_depth_work` and `beaver_wetland_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_beaver_wetland_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real beaver wetland visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never approach lodges, alter dams or feed wildlife.

CLI: `automation-toolkit beaver-wetland-visitor-depth`. Example: `examples/beaver_wetland_visitor_depth_demo.py`.

Scenarios:
- Beaver wetland visitor Intake Labels (beaver_wetland_visitor_depth_work)
- Beaver wetland visitor Wayfinding Labels (beaver_wetland_visitor_depth_work)
- Beaver wetland visitor Queue Labels (beaver_wetland_visitor_depth_work)
- Beaver wetland visitor Stock Labels (beaver_wetland_visitor_depth_work)
- Beaver wetland visitor Accessibility Labels (beaver_wetland_visitor_depth_work)
- Beaver wetland visitor Activity Labels (beaver_wetland_visitor_depth_work)
- Beaver wetland visitor Maintenance Labels (beaver_wetland_visitor_depth_admin)
- Beaver wetland visitor Lost Property Labels (beaver_wetland_visitor_depth_admin)
- Beaver wetland visitor Incident Labels (beaver_wetland_visitor_depth_admin)
- Beaver wetland visitor Event Labels (beaver_wetland_visitor_depth_admin)
- Beaver wetland visitor Volunteer Labels (beaver_wetland_visitor_depth_admin)
- Beaver wetland visitor Handover Labels (beaver_wetland_visitor_depth_admin)
