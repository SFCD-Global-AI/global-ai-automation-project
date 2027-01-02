# Aqueduct visitor depth (plan/simulation)

Grand queue increment 501, v3.2190.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `aqueduct_visitor_depth_work` and `aqueduct_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_aqueduct_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real aqueduct visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never climb structures, enter channels, repair masonry or decide structural safety.

CLI: `automation-toolkit aqueduct-visitor-depth`. Example: `examples/aqueduct_visitor_depth_demo.py`.

Scenarios:
- Aqueduct visitor Intake Labels (aqueduct_visitor_depth_work)
- Aqueduct visitor Wayfinding Labels (aqueduct_visitor_depth_work)
- Aqueduct visitor Queue Labels (aqueduct_visitor_depth_work)
- Aqueduct visitor Stock Labels (aqueduct_visitor_depth_work)
- Aqueduct visitor Accessibility Labels (aqueduct_visitor_depth_work)
- Aqueduct visitor Activity Labels (aqueduct_visitor_depth_work)
- Aqueduct visitor Maintenance Labels (aqueduct_visitor_depth_admin)
- Aqueduct visitor Lost Property Labels (aqueduct_visitor_depth_admin)
- Aqueduct visitor Incident Labels (aqueduct_visitor_depth_admin)
- Aqueduct visitor Event Labels (aqueduct_visitor_depth_admin)
- Aqueduct visitor Volunteer Labels (aqueduct_visitor_depth_admin)
- Aqueduct visitor Handover Labels (aqueduct_visitor_depth_admin)
