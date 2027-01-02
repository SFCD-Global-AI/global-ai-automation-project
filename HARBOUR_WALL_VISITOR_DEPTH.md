# Harbour wall visitor depth (plan/simulation)

Grand queue increment 503, v3.2192.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `harbour_wall_visitor_depth_work` and `harbour_wall_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_harbour_wall_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real harbour wall visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never enter restricted quays, handle mooring lines, board vessels or decide harbour safety.

CLI: `automation-toolkit harbour-wall-visitor-depth`. Example: `examples/harbour_wall_visitor_depth_demo.py`.

Scenarios:
- Harbour wall visitor Intake Labels (harbour_wall_visitor_depth_work)
- Harbour wall visitor Wayfinding Labels (harbour_wall_visitor_depth_work)
- Harbour wall visitor Queue Labels (harbour_wall_visitor_depth_work)
- Harbour wall visitor Stock Labels (harbour_wall_visitor_depth_work)
- Harbour wall visitor Accessibility Labels (harbour_wall_visitor_depth_work)
- Harbour wall visitor Activity Labels (harbour_wall_visitor_depth_work)
- Harbour wall visitor Maintenance Labels (harbour_wall_visitor_depth_admin)
- Harbour wall visitor Lost Property Labels (harbour_wall_visitor_depth_admin)
- Harbour wall visitor Incident Labels (harbour_wall_visitor_depth_admin)
- Harbour wall visitor Event Labels (harbour_wall_visitor_depth_admin)
- Harbour wall visitor Volunteer Labels (harbour_wall_visitor_depth_admin)
- Harbour wall visitor Handover Labels (harbour_wall_visitor_depth_admin)
