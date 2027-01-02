# Blanket bog reserve depth (plan/simulation)

Grand queue increment 492, v3.2181.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `blanket_bog_reserve_depth_work` and `blanket_bog_reserve_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_blanket_bog_reserve_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real blanket bog reserve system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never cut peat, drain, burn vegetation or leave marked routes.

CLI: `automation-toolkit blanket-bog-reserve-depth`. Example: `examples/blanket_bog_reserve_depth_demo.py`.

Scenarios:
- Blanket bog reserve Intake Labels (blanket_bog_reserve_depth_work)
- Blanket bog reserve Wayfinding Labels (blanket_bog_reserve_depth_work)
- Blanket bog reserve Queue Labels (blanket_bog_reserve_depth_work)
- Blanket bog reserve Stock Labels (blanket_bog_reserve_depth_work)
- Blanket bog reserve Accessibility Labels (blanket_bog_reserve_depth_work)
- Blanket bog reserve Activity Labels (blanket_bog_reserve_depth_work)
- Blanket bog reserve Maintenance Labels (blanket_bog_reserve_depth_admin)
- Blanket bog reserve Lost Property Labels (blanket_bog_reserve_depth_admin)
- Blanket bog reserve Incident Labels (blanket_bog_reserve_depth_admin)
- Blanket bog reserve Event Labels (blanket_bog_reserve_depth_admin)
- Blanket bog reserve Volunteer Labels (blanket_bog_reserve_depth_admin)
- Blanket bog reserve Handover Labels (blanket_bog_reserve_depth_admin)
