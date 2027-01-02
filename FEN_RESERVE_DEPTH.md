# Fen reserve depth (plan/simulation)

Grand queue increment 490, v3.2179.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `fen_reserve_depth_work` and `fen_reserve_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_fen_reserve_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real fen reserve system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never drain, cut peat, pick plants or leave boardwalks.

CLI: `automation-toolkit fen-reserve-depth`. Example: `examples/fen_reserve_depth_demo.py`.

Scenarios:
- Fen reserve Intake Labels (fen_reserve_depth_work)
- Fen reserve Wayfinding Labels (fen_reserve_depth_work)
- Fen reserve Queue Labels (fen_reserve_depth_work)
- Fen reserve Stock Labels (fen_reserve_depth_work)
- Fen reserve Accessibility Labels (fen_reserve_depth_work)
- Fen reserve Activity Labels (fen_reserve_depth_work)
- Fen reserve Maintenance Labels (fen_reserve_depth_admin)
- Fen reserve Lost Property Labels (fen_reserve_depth_admin)
- Fen reserve Incident Labels (fen_reserve_depth_admin)
- Fen reserve Event Labels (fen_reserve_depth_admin)
- Fen reserve Volunteer Labels (fen_reserve_depth_admin)
- Fen reserve Handover Labels (fen_reserve_depth_admin)
