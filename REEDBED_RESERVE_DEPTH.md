# Reedbed reserve depth (plan/simulation)

Grand queue increment 489, v3.2178.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `reedbed_reserve_depth_work` and `reedbed_reserve_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_reedbed_reserve_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real reedbed reserve system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never cut reeds, burn vegetation, disturb nesting birds or enter water.

CLI: `automation-toolkit reedbed-reserve-depth`. Example: `examples/reedbed_reserve_depth_demo.py`.

Scenarios:
- Reedbed reserve Intake Labels (reedbed_reserve_depth_work)
- Reedbed reserve Wayfinding Labels (reedbed_reserve_depth_work)
- Reedbed reserve Queue Labels (reedbed_reserve_depth_work)
- Reedbed reserve Stock Labels (reedbed_reserve_depth_work)
- Reedbed reserve Accessibility Labels (reedbed_reserve_depth_work)
- Reedbed reserve Activity Labels (reedbed_reserve_depth_work)
- Reedbed reserve Maintenance Labels (reedbed_reserve_depth_admin)
- Reedbed reserve Lost Property Labels (reedbed_reserve_depth_admin)
- Reedbed reserve Incident Labels (reedbed_reserve_depth_admin)
- Reedbed reserve Event Labels (reedbed_reserve_depth_admin)
- Reedbed reserve Volunteer Labels (reedbed_reserve_depth_admin)
- Reedbed reserve Handover Labels (reedbed_reserve_depth_admin)
