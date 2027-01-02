# Limestone pavement visitor depth (plan/simulation)

Grand queue increment 494, v3.2183.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `limestone_pavement_visitor_depth_work` and `limestone_pavement_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_limestone_pavement_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real limestone pavement visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never remove stone, damage pavement, pick plants or enter fissures.

CLI: `automation-toolkit limestone-pavement-visitor-depth`. Example: `examples/limestone_pavement_visitor_depth_demo.py`.

Scenarios:
- Limestone pavement visitor Intake Labels (limestone_pavement_visitor_depth_work)
- Limestone pavement visitor Wayfinding Labels (limestone_pavement_visitor_depth_work)
- Limestone pavement visitor Queue Labels (limestone_pavement_visitor_depth_work)
- Limestone pavement visitor Stock Labels (limestone_pavement_visitor_depth_work)
- Limestone pavement visitor Accessibility Labels (limestone_pavement_visitor_depth_work)
- Limestone pavement visitor Activity Labels (limestone_pavement_visitor_depth_work)
- Limestone pavement visitor Maintenance Labels (limestone_pavement_visitor_depth_admin)
- Limestone pavement visitor Lost Property Labels (limestone_pavement_visitor_depth_admin)
- Limestone pavement visitor Incident Labels (limestone_pavement_visitor_depth_admin)
- Limestone pavement visitor Event Labels (limestone_pavement_visitor_depth_admin)
- Limestone pavement visitor Volunteer Labels (limestone_pavement_visitor_depth_admin)
- Limestone pavement visitor Handover Labels (limestone_pavement_visitor_depth_admin)
