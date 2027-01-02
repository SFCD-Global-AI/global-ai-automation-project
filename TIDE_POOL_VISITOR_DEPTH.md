# Tide pool visitor depth (plan/simulation)

Grand queue increment 480, v3.2169.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `tide_pool_visitor_depth_work` and `tide_pool_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_tide_pool_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real tide pool visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never remove creatures, turn rocks or enter surf zones.

CLI: `automation-toolkit tide-pool-visitor-depth`. Example: `examples/tide_pool_visitor_depth_demo.py`.

Scenarios:
- Tide pool visitor Intake Labels (tide_pool_visitor_depth_work)
- Tide pool visitor Wayfinding Labels (tide_pool_visitor_depth_work)
- Tide pool visitor Queue Labels (tide_pool_visitor_depth_work)
- Tide pool visitor Stock Labels (tide_pool_visitor_depth_work)
- Tide pool visitor Accessibility Labels (tide_pool_visitor_depth_work)
- Tide pool visitor Activity Labels (tide_pool_visitor_depth_work)
- Tide pool visitor Maintenance Labels (tide_pool_visitor_depth_admin)
- Tide pool visitor Lost Property Labels (tide_pool_visitor_depth_admin)
- Tide pool visitor Incident Labels (tide_pool_visitor_depth_admin)
- Tide pool visitor Event Labels (tide_pool_visitor_depth_admin)
- Tide pool visitor Volunteer Labels (tide_pool_visitor_depth_admin)
- Tide pool visitor Handover Labels (tide_pool_visitor_depth_admin)
