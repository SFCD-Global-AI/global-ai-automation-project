# Community orchard depth (plan/simulation)

Grand queue increment 468, v3.2157.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `community_orchard_depth_work` and `community_orchard_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_community_orchard_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real community orchard system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never spray chemicals, climb ladders alone or cut trees.

CLI: `automation-toolkit community-orchard-depth`. Example: `examples/community_orchard_depth_demo.py`.

Scenarios:
- Community orchard Intake Labels (community_orchard_depth_work)
- Community orchard Wayfinding Labels (community_orchard_depth_work)
- Community orchard Queue Labels (community_orchard_depth_work)
- Community orchard Stock Labels (community_orchard_depth_work)
- Community orchard Accessibility Labels (community_orchard_depth_work)
- Community orchard Activity Labels (community_orchard_depth_work)
- Community orchard Maintenance Labels (community_orchard_depth_admin)
- Community orchard Lost Property Labels (community_orchard_depth_admin)
- Community orchard Incident Labels (community_orchard_depth_admin)
- Community orchard Event Labels (community_orchard_depth_admin)
- Community orchard Volunteer Labels (community_orchard_depth_admin)
- Community orchard Handover Labels (community_orchard_depth_admin)
