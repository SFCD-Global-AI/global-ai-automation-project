# Village green depth (plan/simulation)

Grand queue increment 507, v3.2196.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `village_green_depth_work` and `village_green_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_village_green_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real village green system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never decide permits, cut trees, spray chemicals or collect visitor data.

CLI: `automation-toolkit village-green-depth`. Example: `examples/village_green_depth_demo.py`.

Scenarios:
- Village green Intake Labels (village_green_depth_work)
- Village green Wayfinding Labels (village_green_depth_work)
- Village green Queue Labels (village_green_depth_work)
- Village green Stock Labels (village_green_depth_work)
- Village green Accessibility Labels (village_green_depth_work)
- Village green Activity Labels (village_green_depth_work)
- Village green Maintenance Labels (village_green_depth_admin)
- Village green Lost Property Labels (village_green_depth_admin)
- Village green Incident Labels (village_green_depth_admin)
- Village green Event Labels (village_green_depth_admin)
- Village green Volunteer Labels (village_green_depth_admin)
- Village green Handover Labels (village_green_depth_admin)
