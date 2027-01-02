# Promenade visitor depth (plan/simulation)

Grand queue increment 505, v3.2194.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `promenade_visitor_depth_work` and `promenade_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_promenade_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real promenade visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never block accessible routes, ride where prohibited, disturb wildlife or decide event safety.

CLI: `automation-toolkit promenade-visitor-depth`. Example: `examples/promenade_visitor_depth_demo.py`.

Scenarios:
- Promenade visitor Intake Labels (promenade_visitor_depth_work)
- Promenade visitor Wayfinding Labels (promenade_visitor_depth_work)
- Promenade visitor Queue Labels (promenade_visitor_depth_work)
- Promenade visitor Stock Labels (promenade_visitor_depth_work)
- Promenade visitor Accessibility Labels (promenade_visitor_depth_work)
- Promenade visitor Activity Labels (promenade_visitor_depth_work)
- Promenade visitor Maintenance Labels (promenade_visitor_depth_admin)
- Promenade visitor Lost Property Labels (promenade_visitor_depth_admin)
- Promenade visitor Incident Labels (promenade_visitor_depth_admin)
- Promenade visitor Event Labels (promenade_visitor_depth_admin)
- Promenade visitor Volunteer Labels (promenade_visitor_depth_admin)
- Promenade visitor Handover Labels (promenade_visitor_depth_admin)
