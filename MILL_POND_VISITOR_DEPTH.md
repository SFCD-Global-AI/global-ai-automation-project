# Mill pond visitor depth (plan/simulation)

Grand queue increment 498, v3.2187.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `mill_pond_visitor_depth_work` and `mill_pond_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_mill_pond_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real mill pond visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never operate sluices, enter water, disturb fauna or repair structures.

CLI: `automation-toolkit mill-pond-visitor-depth`. Example: `examples/mill_pond_visitor_depth_demo.py`.

Scenarios:
- Mill pond visitor Intake Labels (mill_pond_visitor_depth_work)
- Mill pond visitor Wayfinding Labels (mill_pond_visitor_depth_work)
- Mill pond visitor Queue Labels (mill_pond_visitor_depth_work)
- Mill pond visitor Stock Labels (mill_pond_visitor_depth_work)
- Mill pond visitor Accessibility Labels (mill_pond_visitor_depth_work)
- Mill pond visitor Activity Labels (mill_pond_visitor_depth_work)
- Mill pond visitor Maintenance Labels (mill_pond_visitor_depth_admin)
- Mill pond visitor Lost Property Labels (mill_pond_visitor_depth_admin)
- Mill pond visitor Incident Labels (mill_pond_visitor_depth_admin)
- Mill pond visitor Event Labels (mill_pond_visitor_depth_admin)
- Mill pond visitor Volunteer Labels (mill_pond_visitor_depth_admin)
- Mill pond visitor Handover Labels (mill_pond_visitor_depth_admin)
