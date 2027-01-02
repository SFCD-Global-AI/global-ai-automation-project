# Dune slack reserve depth (plan/simulation)

Grand queue increment 488, v3.2177.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `dune_slack_reserve_depth_work` and `dune_slack_reserve_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_dune_slack_reserve_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real dune slack reserve system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never leave boardwalks, pick plants, disturb amphibians or drain water.

CLI: `automation-toolkit dune-slack-reserve-depth`. Example: `examples/dune_slack_reserve_depth_demo.py`.

Scenarios:
- Dune slack reserve Intake Labels (dune_slack_reserve_depth_work)
- Dune slack reserve Wayfinding Labels (dune_slack_reserve_depth_work)
- Dune slack reserve Queue Labels (dune_slack_reserve_depth_work)
- Dune slack reserve Stock Labels (dune_slack_reserve_depth_work)
- Dune slack reserve Accessibility Labels (dune_slack_reserve_depth_work)
- Dune slack reserve Activity Labels (dune_slack_reserve_depth_work)
- Dune slack reserve Maintenance Labels (dune_slack_reserve_depth_admin)
- Dune slack reserve Lost Property Labels (dune_slack_reserve_depth_admin)
- Dune slack reserve Incident Labels (dune_slack_reserve_depth_admin)
- Dune slack reserve Event Labels (dune_slack_reserve_depth_admin)
- Dune slack reserve Volunteer Labels (dune_slack_reserve_depth_admin)
- Dune slack reserve Handover Labels (dune_slack_reserve_depth_admin)
