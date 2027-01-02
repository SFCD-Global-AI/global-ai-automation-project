# Pollinator garden depth (plan/simulation)

Grand queue increment 471, v3.2160.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `pollinator_garden_depth_work` and `pollinator_garden_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_pollinator_garden_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real pollinator garden system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never spray insecticide, handle nests or introduce species.

CLI: `automation-toolkit pollinator-garden-depth`. Example: `examples/pollinator_garden_depth_demo.py`.

Scenarios:
- Pollinator garden Intake Labels (pollinator_garden_depth_work)
- Pollinator garden Wayfinding Labels (pollinator_garden_depth_work)
- Pollinator garden Queue Labels (pollinator_garden_depth_work)
- Pollinator garden Stock Labels (pollinator_garden_depth_work)
- Pollinator garden Accessibility Labels (pollinator_garden_depth_work)
- Pollinator garden Activity Labels (pollinator_garden_depth_work)
- Pollinator garden Maintenance Labels (pollinator_garden_depth_admin)
- Pollinator garden Lost Property Labels (pollinator_garden_depth_admin)
- Pollinator garden Incident Labels (pollinator_garden_depth_admin)
- Pollinator garden Event Labels (pollinator_garden_depth_admin)
- Pollinator garden Volunteer Labels (pollinator_garden_depth_admin)
- Pollinator garden Handover Labels (pollinator_garden_depth_admin)
