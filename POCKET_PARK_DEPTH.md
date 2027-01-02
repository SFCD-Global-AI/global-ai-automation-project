# Pocket park depth (plan/simulation)

Grand queue increment 509, v3.2198.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `pocket_park_depth_work` and `pocket_park_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_pocket_park_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real pocket park system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never cut trees, spray chemicals, repair electrics or collect visitor data.

CLI: `automation-toolkit pocket-park-depth`. Example: `examples/pocket_park_depth_demo.py`.

Scenarios:
- Pocket park Intake Labels (pocket_park_depth_work)
- Pocket park Wayfinding Labels (pocket_park_depth_work)
- Pocket park Queue Labels (pocket_park_depth_work)
- Pocket park Stock Labels (pocket_park_depth_work)
- Pocket park Accessibility Labels (pocket_park_depth_work)
- Pocket park Activity Labels (pocket_park_depth_work)
- Pocket park Maintenance Labels (pocket_park_depth_admin)
- Pocket park Lost Property Labels (pocket_park_depth_admin)
- Pocket park Incident Labels (pocket_park_depth_admin)
- Pocket park Event Labels (pocket_park_depth_admin)
- Pocket park Volunteer Labels (pocket_park_depth_admin)
- Pocket park Handover Labels (pocket_park_depth_admin)
