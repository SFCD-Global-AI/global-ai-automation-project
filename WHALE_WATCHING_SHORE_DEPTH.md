# Whale watching shore depth (plan/simulation)

Grand queue increment 479, v3.2168.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `whale_watching_shore_depth_work` and `whale_watching_shore_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_whale_watching_shore_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real whale watching shore system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never launch boats, approach whales or issue official alerts.

CLI: `automation-toolkit whale-watching-shore-depth`. Example: `examples/whale_watching_shore_depth_demo.py`.

Scenarios:
- Whale watching shore Intake Labels (whale_watching_shore_depth_work)
- Whale watching shore Wayfinding Labels (whale_watching_shore_depth_work)
- Whale watching shore Queue Labels (whale_watching_shore_depth_work)
- Whale watching shore Stock Labels (whale_watching_shore_depth_work)
- Whale watching shore Accessibility Labels (whale_watching_shore_depth_work)
- Whale watching shore Activity Labels (whale_watching_shore_depth_work)
- Whale watching shore Maintenance Labels (whale_watching_shore_depth_admin)
- Whale watching shore Lost Property Labels (whale_watching_shore_depth_admin)
- Whale watching shore Incident Labels (whale_watching_shore_depth_admin)
- Whale watching shore Event Labels (whale_watching_shore_depth_admin)
- Whale watching shore Volunteer Labels (whale_watching_shore_depth_admin)
- Whale watching shore Handover Labels (whale_watching_shore_depth_admin)
