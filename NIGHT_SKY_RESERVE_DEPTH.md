# Night sky reserve depth (plan/simulation)

Grand queue increment 472, v3.2161.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `night_sky_reserve_depth_work` and `night_sky_reserve_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_night_sky_reserve_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real night sky reserve system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never operate public telescopes alone or collect visitor data.

CLI: `automation-toolkit night-sky-reserve-depth`. Example: `examples/night_sky_reserve_depth_demo.py`.

Scenarios:
- Night sky reserve Intake Labels (night_sky_reserve_depth_work)
- Night sky reserve Wayfinding Labels (night_sky_reserve_depth_work)
- Night sky reserve Queue Labels (night_sky_reserve_depth_work)
- Night sky reserve Stock Labels (night_sky_reserve_depth_work)
- Night sky reserve Accessibility Labels (night_sky_reserve_depth_work)
- Night sky reserve Activity Labels (night_sky_reserve_depth_work)
- Night sky reserve Maintenance Labels (night_sky_reserve_depth_admin)
- Night sky reserve Lost Property Labels (night_sky_reserve_depth_admin)
- Night sky reserve Incident Labels (night_sky_reserve_depth_admin)
- Night sky reserve Event Labels (night_sky_reserve_depth_admin)
- Night sky reserve Volunteer Labels (night_sky_reserve_depth_admin)
- Night sky reserve Handover Labels (night_sky_reserve_depth_admin)
