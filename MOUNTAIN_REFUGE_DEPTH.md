# Mountain refuge depth (plan/simulation)

Grand queue increment 465, v3.2154.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `mountain_refuge_depth_work` and `mountain_refuge_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_mountain_refuge_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real mountain refuge system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never lead rescues, operate lifts or decide route safety.

CLI: `automation-toolkit mountain-refuge-depth`. Example: `examples/mountain_refuge_depth_demo.py`.

Scenarios:
- Mountain refuge Intake Labels (mountain_refuge_depth_work)
- Mountain refuge Wayfinding Labels (mountain_refuge_depth_work)
- Mountain refuge Queue Labels (mountain_refuge_depth_work)
- Mountain refuge Stock Labels (mountain_refuge_depth_work)
- Mountain refuge Accessibility Labels (mountain_refuge_depth_work)
- Mountain refuge Activity Labels (mountain_refuge_depth_work)
- Mountain refuge Maintenance Labels (mountain_refuge_depth_admin)
- Mountain refuge Lost Property Labels (mountain_refuge_depth_admin)
- Mountain refuge Incident Labels (mountain_refuge_depth_admin)
- Mountain refuge Event Labels (mountain_refuge_depth_admin)
- Mountain refuge Volunteer Labels (mountain_refuge_depth_admin)
- Mountain refuge Handover Labels (mountain_refuge_depth_admin)
