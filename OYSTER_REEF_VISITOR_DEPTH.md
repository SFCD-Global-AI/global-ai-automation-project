# Oyster reef visitor depth (plan/simulation)

Grand queue increment 484, v3.2173.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `oyster_reef_visitor_depth_work` and `oyster_reef_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_oyster_reef_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real oyster reef visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never harvest oysters, handle reef material, disturb fauna or enter restricted water.

CLI: `automation-toolkit oyster-reef-visitor-depth`. Example: `examples/oyster_reef_visitor_depth_demo.py`.

Scenarios:
- Oyster reef visitor Intake Labels (oyster_reef_visitor_depth_work)
- Oyster reef visitor Wayfinding Labels (oyster_reef_visitor_depth_work)
- Oyster reef visitor Queue Labels (oyster_reef_visitor_depth_work)
- Oyster reef visitor Stock Labels (oyster_reef_visitor_depth_work)
- Oyster reef visitor Accessibility Labels (oyster_reef_visitor_depth_work)
- Oyster reef visitor Activity Labels (oyster_reef_visitor_depth_work)
- Oyster reef visitor Maintenance Labels (oyster_reef_visitor_depth_admin)
- Oyster reef visitor Lost Property Labels (oyster_reef_visitor_depth_admin)
- Oyster reef visitor Incident Labels (oyster_reef_visitor_depth_admin)
- Oyster reef visitor Event Labels (oyster_reef_visitor_depth_admin)
- Oyster reef visitor Volunteer Labels (oyster_reef_visitor_depth_admin)
- Oyster reef visitor Handover Labels (oyster_reef_visitor_depth_admin)
