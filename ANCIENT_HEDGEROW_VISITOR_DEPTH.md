# Ancient hedgerow visitor depth (plan/simulation)

Grand queue increment 495, v3.2184.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `ancient_hedgerow_visitor_depth_work` and `ancient_hedgerow_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_ancient_hedgerow_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real ancient hedgerow visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never cut hedges, remove plants, disturb nesting birds or spray chemicals.

CLI: `automation-toolkit ancient-hedgerow-visitor-depth`. Example: `examples/ancient_hedgerow_visitor_depth_demo.py`.

Scenarios:
- Ancient hedgerow visitor Intake Labels (ancient_hedgerow_visitor_depth_work)
- Ancient hedgerow visitor Wayfinding Labels (ancient_hedgerow_visitor_depth_work)
- Ancient hedgerow visitor Queue Labels (ancient_hedgerow_visitor_depth_work)
- Ancient hedgerow visitor Stock Labels (ancient_hedgerow_visitor_depth_work)
- Ancient hedgerow visitor Accessibility Labels (ancient_hedgerow_visitor_depth_work)
- Ancient hedgerow visitor Activity Labels (ancient_hedgerow_visitor_depth_work)
- Ancient hedgerow visitor Maintenance Labels (ancient_hedgerow_visitor_depth_admin)
- Ancient hedgerow visitor Lost Property Labels (ancient_hedgerow_visitor_depth_admin)
- Ancient hedgerow visitor Incident Labels (ancient_hedgerow_visitor_depth_admin)
- Ancient hedgerow visitor Event Labels (ancient_hedgerow_visitor_depth_admin)
- Ancient hedgerow visitor Volunteer Labels (ancient_hedgerow_visitor_depth_admin)
- Ancient hedgerow visitor Handover Labels (ancient_hedgerow_visitor_depth_admin)
