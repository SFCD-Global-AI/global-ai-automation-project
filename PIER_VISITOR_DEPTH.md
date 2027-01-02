# Pier visitor depth (plan/simulation)

Grand queue increment 504, v3.2193.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `pier_visitor_depth_work` and `pier_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_pier_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real pier visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never climb railings, fish where prohibited, enter restricted areas or decide structural safety.

CLI: `automation-toolkit pier-visitor-depth`. Example: `examples/pier_visitor_depth_demo.py`.

Scenarios:
- Pier visitor Intake Labels (pier_visitor_depth_work)
- Pier visitor Wayfinding Labels (pier_visitor_depth_work)
- Pier visitor Queue Labels (pier_visitor_depth_work)
- Pier visitor Stock Labels (pier_visitor_depth_work)
- Pier visitor Accessibility Labels (pier_visitor_depth_work)
- Pier visitor Activity Labels (pier_visitor_depth_work)
- Pier visitor Maintenance Labels (pier_visitor_depth_admin)
- Pier visitor Lost Property Labels (pier_visitor_depth_admin)
- Pier visitor Incident Labels (pier_visitor_depth_admin)
- Pier visitor Event Labels (pier_visitor_depth_admin)
- Pier visitor Volunteer Labels (pier_visitor_depth_admin)
- Pier visitor Handover Labels (pier_visitor_depth_admin)
