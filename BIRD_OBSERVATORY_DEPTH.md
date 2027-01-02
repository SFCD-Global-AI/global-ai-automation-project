# Bird observatory depth (plan/simulation)

Grand queue increment 474, v3.2163.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `bird_observatory_depth_work` and `bird_observatory_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_bird_observatory_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real bird observatory system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never handle birds, use playback calls or enter ringing areas.

CLI: `automation-toolkit bird-observatory-depth`. Example: `examples/bird_observatory_depth_demo.py`.

Scenarios:
- Bird observatory Intake Labels (bird_observatory_depth_work)
- Bird observatory Wayfinding Labels (bird_observatory_depth_work)
- Bird observatory Queue Labels (bird_observatory_depth_work)
- Bird observatory Stock Labels (bird_observatory_depth_work)
- Bird observatory Accessibility Labels (bird_observatory_depth_work)
- Bird observatory Activity Labels (bird_observatory_depth_work)
- Bird observatory Maintenance Labels (bird_observatory_depth_admin)
- Bird observatory Lost Property Labels (bird_observatory_depth_admin)
- Bird observatory Incident Labels (bird_observatory_depth_admin)
- Bird observatory Event Labels (bird_observatory_depth_admin)
- Bird observatory Volunteer Labels (bird_observatory_depth_admin)
- Bird observatory Handover Labels (bird_observatory_depth_admin)
