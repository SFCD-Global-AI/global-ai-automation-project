# Bat roost visitor depth (plan/simulation)

Grand queue increment 475, v3.2164.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `bat_roost_visitor_depth_work` and `bat_roost_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_bat_roost_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real bat roost visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never handle bats, enter roosts or shine lights at roosts.

CLI: `automation-toolkit bat-roost-visitor-depth`. Example: `examples/bat_roost_visitor_depth_demo.py`.

Scenarios:
- Bat roost visitor Intake Labels (bat_roost_visitor_depth_work)
- Bat roost visitor Wayfinding Labels (bat_roost_visitor_depth_work)
- Bat roost visitor Queue Labels (bat_roost_visitor_depth_work)
- Bat roost visitor Stock Labels (bat_roost_visitor_depth_work)
- Bat roost visitor Accessibility Labels (bat_roost_visitor_depth_work)
- Bat roost visitor Activity Labels (bat_roost_visitor_depth_work)
- Bat roost visitor Maintenance Labels (bat_roost_visitor_depth_admin)
- Bat roost visitor Lost Property Labels (bat_roost_visitor_depth_admin)
- Bat roost visitor Incident Labels (bat_roost_visitor_depth_admin)
- Bat roost visitor Event Labels (bat_roost_visitor_depth_admin)
- Bat roost visitor Volunteer Labels (bat_roost_visitor_depth_admin)
- Bat roost visitor Handover Labels (bat_roost_visitor_depth_admin)
