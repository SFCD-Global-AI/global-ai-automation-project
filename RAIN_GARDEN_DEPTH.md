# Rain garden depth (plan/simulation)

Grand queue increment 470, v3.2159.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `rain_garden_depth_work` and `rain_garden_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_rain_garden_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real rain garden system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never alter drainage, use chemicals or enter flooded areas.

CLI: `automation-toolkit rain-garden-depth`. Example: `examples/rain_garden_depth_demo.py`.

Scenarios:
- Rain garden Intake Labels (rain_garden_depth_work)
- Rain garden Wayfinding Labels (rain_garden_depth_work)
- Rain garden Queue Labels (rain_garden_depth_work)
- Rain garden Stock Labels (rain_garden_depth_work)
- Rain garden Accessibility Labels (rain_garden_depth_work)
- Rain garden Activity Labels (rain_garden_depth_work)
- Rain garden Maintenance Labels (rain_garden_depth_admin)
- Rain garden Lost Property Labels (rain_garden_depth_admin)
- Rain garden Incident Labels (rain_garden_depth_admin)
- Rain garden Event Labels (rain_garden_depth_admin)
- Rain garden Volunteer Labels (rain_garden_depth_admin)
- Rain garden Handover Labels (rain_garden_depth_admin)
