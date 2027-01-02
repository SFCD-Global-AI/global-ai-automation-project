# Viaduct visitor depth (plan/simulation)

Grand queue increment 502, v3.2191.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `viaduct_visitor_depth_work` and `viaduct_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_viaduct_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real viaduct visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never climb structures, enter restricted areas, repair masonry or decide structural safety.

CLI: `automation-toolkit viaduct-visitor-depth`. Example: `examples/viaduct_visitor_depth_demo.py`.

Scenarios:
- Viaduct visitor Intake Labels (viaduct_visitor_depth_work)
- Viaduct visitor Wayfinding Labels (viaduct_visitor_depth_work)
- Viaduct visitor Queue Labels (viaduct_visitor_depth_work)
- Viaduct visitor Stock Labels (viaduct_visitor_depth_work)
- Viaduct visitor Accessibility Labels (viaduct_visitor_depth_work)
- Viaduct visitor Activity Labels (viaduct_visitor_depth_work)
- Viaduct visitor Maintenance Labels (viaduct_visitor_depth_admin)
- Viaduct visitor Lost Property Labels (viaduct_visitor_depth_admin)
- Viaduct visitor Incident Labels (viaduct_visitor_depth_admin)
- Viaduct visitor Event Labels (viaduct_visitor_depth_admin)
- Viaduct visitor Volunteer Labels (viaduct_visitor_depth_admin)
- Viaduct visitor Handover Labels (viaduct_visitor_depth_admin)
