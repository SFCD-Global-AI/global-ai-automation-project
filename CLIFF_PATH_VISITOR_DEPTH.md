# Cliff path visitor depth (plan/simulation)

Grand queue increment 485, v3.2174.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `cliff_path_visitor_depth_work` and `cliff_path_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_cliff_path_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real cliff path visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never leave marked paths, climb cliffs, approach edges or decide route safety.

CLI: `automation-toolkit cliff-path-visitor-depth`. Example: `examples/cliff_path_visitor_depth_demo.py`.

Scenarios:
- Cliff path visitor Intake Labels (cliff_path_visitor_depth_work)
- Cliff path visitor Wayfinding Labels (cliff_path_visitor_depth_work)
- Cliff path visitor Queue Labels (cliff_path_visitor_depth_work)
- Cliff path visitor Stock Labels (cliff_path_visitor_depth_work)
- Cliff path visitor Accessibility Labels (cliff_path_visitor_depth_work)
- Cliff path visitor Activity Labels (cliff_path_visitor_depth_work)
- Cliff path visitor Maintenance Labels (cliff_path_visitor_depth_admin)
- Cliff path visitor Lost Property Labels (cliff_path_visitor_depth_admin)
- Cliff path visitor Incident Labels (cliff_path_visitor_depth_admin)
- Cliff path visitor Event Labels (cliff_path_visitor_depth_admin)
- Cliff path visitor Volunteer Labels (cliff_path_visitor_depth_admin)
- Cliff path visitor Handover Labels (cliff_path_visitor_depth_admin)
