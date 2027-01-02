# Dark sky park depth (plan/simulation)

Grand queue increment 473, v3.2162.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `dark_sky_park_depth_work` and `dark_sky_park_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_dark_sky_park_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real dark sky park system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never lead night walks alone or collect visitor data.

CLI: `automation-toolkit dark-sky-park-depth`. Example: `examples/dark_sky_park_depth_demo.py`.

Scenarios:
- Dark sky park Intake Labels (dark_sky_park_depth_work)
- Dark sky park Wayfinding Labels (dark_sky_park_depth_work)
- Dark sky park Queue Labels (dark_sky_park_depth_work)
- Dark sky park Stock Labels (dark_sky_park_depth_work)
- Dark sky park Accessibility Labels (dark_sky_park_depth_work)
- Dark sky park Activity Labels (dark_sky_park_depth_work)
- Dark sky park Maintenance Labels (dark_sky_park_depth_admin)
- Dark sky park Lost Property Labels (dark_sky_park_depth_admin)
- Dark sky park Incident Labels (dark_sky_park_depth_admin)
- Dark sky park Event Labels (dark_sky_park_depth_admin)
- Dark sky park Volunteer Labels (dark_sky_park_depth_admin)
- Dark sky park Handover Labels (dark_sky_park_depth_admin)
