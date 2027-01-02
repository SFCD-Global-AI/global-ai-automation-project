# Raised bog reserve depth (plan/simulation)

Grand queue increment 491, v3.2180.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `raised_bog_reserve_depth_work` and `raised_bog_reserve_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_raised_bog_reserve_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real raised bog reserve system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never cut peat, drain, light fires or leave boardwalks.

CLI: `automation-toolkit raised-bog-reserve-depth`. Example: `examples/raised_bog_reserve_depth_demo.py`.

Scenarios:
- Raised bog reserve Intake Labels (raised_bog_reserve_depth_work)
- Raised bog reserve Wayfinding Labels (raised_bog_reserve_depth_work)
- Raised bog reserve Queue Labels (raised_bog_reserve_depth_work)
- Raised bog reserve Stock Labels (raised_bog_reserve_depth_work)
- Raised bog reserve Accessibility Labels (raised_bog_reserve_depth_work)
- Raised bog reserve Activity Labels (raised_bog_reserve_depth_work)
- Raised bog reserve Maintenance Labels (raised_bog_reserve_depth_admin)
- Raised bog reserve Lost Property Labels (raised_bog_reserve_depth_admin)
- Raised bog reserve Incident Labels (raised_bog_reserve_depth_admin)
- Raised bog reserve Event Labels (raised_bog_reserve_depth_admin)
- Raised bog reserve Volunteer Labels (raised_bog_reserve_depth_admin)
- Raised bog reserve Handover Labels (raised_bog_reserve_depth_admin)
