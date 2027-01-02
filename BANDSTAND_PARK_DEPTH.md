# Bandstand park depth (plan/simulation)

Grand queue increment 506, v3.2195.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `bandstand_park_depth_work` and `bandstand_park_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_bandstand_park_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real bandstand park system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never repair electrics, operate rigging, decide event permits or collect visitor data.

CLI: `automation-toolkit bandstand-park-depth`. Example: `examples/bandstand_park_depth_demo.py`.

Scenarios:
- Bandstand park Intake Labels (bandstand_park_depth_work)
- Bandstand park Wayfinding Labels (bandstand_park_depth_work)
- Bandstand park Queue Labels (bandstand_park_depth_work)
- Bandstand park Stock Labels (bandstand_park_depth_work)
- Bandstand park Accessibility Labels (bandstand_park_depth_work)
- Bandstand park Activity Labels (bandstand_park_depth_work)
- Bandstand park Maintenance Labels (bandstand_park_depth_admin)
- Bandstand park Lost Property Labels (bandstand_park_depth_admin)
- Bandstand park Incident Labels (bandstand_park_depth_admin)
- Bandstand park Event Labels (bandstand_park_depth_admin)
- Bandstand park Volunteer Labels (bandstand_park_depth_admin)
- Bandstand park Handover Labels (bandstand_park_depth_admin)
