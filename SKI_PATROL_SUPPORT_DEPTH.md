# Ski patrol support depth (plan/simulation)

Grand queue increment 466, v3.2155.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `ski_patrol_support_depth_work` and `ski_patrol_support_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_ski_patrol_support_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real ski patrol support system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never rescue skiers, treat injuries or open closed runs.

CLI: `automation-toolkit ski-patrol-support-depth`. Example: `examples/ski_patrol_support_depth_demo.py`.

Scenarios:
- Ski patrol support Intake Labels (ski_patrol_support_depth_work)
- Ski patrol support Wayfinding Labels (ski_patrol_support_depth_work)
- Ski patrol support Queue Labels (ski_patrol_support_depth_work)
- Ski patrol support Stock Labels (ski_patrol_support_depth_work)
- Ski patrol support Accessibility Labels (ski_patrol_support_depth_work)
- Ski patrol support Activity Labels (ski_patrol_support_depth_work)
- Ski patrol support Maintenance Labels (ski_patrol_support_depth_admin)
- Ski patrol support Lost Property Labels (ski_patrol_support_depth_admin)
- Ski patrol support Incident Labels (ski_patrol_support_depth_admin)
- Ski patrol support Event Labels (ski_patrol_support_depth_admin)
- Ski patrol support Volunteer Labels (ski_patrol_support_depth_admin)
- Ski patrol support Handover Labels (ski_patrol_support_depth_admin)
