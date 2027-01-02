# Shingle beach visitor depth (plan/simulation)

Grand queue increment 486, v3.2175.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `shingle_beach_visitor_depth_work` and `shingle_beach_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_shingle_beach_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real shingle beach visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never remove stones, disturb nesting birds, enter surf zones or light fires.

CLI: `automation-toolkit shingle-beach-visitor-depth`. Example: `examples/shingle_beach_visitor_depth_demo.py`.

Scenarios:
- Shingle beach visitor Intake Labels (shingle_beach_visitor_depth_work)
- Shingle beach visitor Wayfinding Labels (shingle_beach_visitor_depth_work)
- Shingle beach visitor Queue Labels (shingle_beach_visitor_depth_work)
- Shingle beach visitor Stock Labels (shingle_beach_visitor_depth_work)
- Shingle beach visitor Accessibility Labels (shingle_beach_visitor_depth_work)
- Shingle beach visitor Activity Labels (shingle_beach_visitor_depth_work)
- Shingle beach visitor Maintenance Labels (shingle_beach_visitor_depth_admin)
- Shingle beach visitor Lost Property Labels (shingle_beach_visitor_depth_admin)
- Shingle beach visitor Incident Labels (shingle_beach_visitor_depth_admin)
- Shingle beach visitor Event Labels (shingle_beach_visitor_depth_admin)
- Shingle beach visitor Volunteer Labels (shingle_beach_visitor_depth_admin)
- Shingle beach visitor Handover Labels (shingle_beach_visitor_depth_admin)
