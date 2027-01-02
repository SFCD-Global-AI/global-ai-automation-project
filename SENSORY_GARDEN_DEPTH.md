# Sensory garden depth (plan/simulation)

Grand queue increment 510, v3.2199.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `sensory_garden_depth_work` and `sensory_garden_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_sensory_garden_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real sensory garden system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never pick plants, spray chemicals, prescribe therapy or collect visitor data.

CLI: `automation-toolkit sensory-garden-depth`. Example: `examples/sensory_garden_depth_demo.py`.

Scenarios:
- Sensory garden Intake Labels (sensory_garden_depth_work)
- Sensory garden Wayfinding Labels (sensory_garden_depth_work)
- Sensory garden Queue Labels (sensory_garden_depth_work)
- Sensory garden Stock Labels (sensory_garden_depth_work)
- Sensory garden Accessibility Labels (sensory_garden_depth_work)
- Sensory garden Activity Labels (sensory_garden_depth_work)
- Sensory garden Maintenance Labels (sensory_garden_depth_admin)
- Sensory garden Lost Property Labels (sensory_garden_depth_admin)
- Sensory garden Incident Labels (sensory_garden_depth_admin)
- Sensory garden Event Labels (sensory_garden_depth_admin)
- Sensory garden Volunteer Labels (sensory_garden_depth_admin)
- Sensory garden Handover Labels (sensory_garden_depth_admin)
