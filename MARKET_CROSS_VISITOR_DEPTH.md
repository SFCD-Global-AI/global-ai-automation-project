# Market cross visitor depth (plan/simulation)

Grand queue increment 508, v3.2197.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `market_cross_visitor_depth_work` and `market_cross_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_market_cross_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real market cross visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never climb monuments, restore stone, decide permits or collect visitor data.

CLI: `automation-toolkit market-cross-visitor-depth`. Example: `examples/market_cross_visitor_depth_demo.py`.

Scenarios:
- Market cross visitor Intake Labels (market_cross_visitor_depth_work)
- Market cross visitor Wayfinding Labels (market_cross_visitor_depth_work)
- Market cross visitor Queue Labels (market_cross_visitor_depth_work)
- Market cross visitor Stock Labels (market_cross_visitor_depth_work)
- Market cross visitor Accessibility Labels (market_cross_visitor_depth_work)
- Market cross visitor Activity Labels (market_cross_visitor_depth_work)
- Market cross visitor Maintenance Labels (market_cross_visitor_depth_admin)
- Market cross visitor Lost Property Labels (market_cross_visitor_depth_admin)
- Market cross visitor Incident Labels (market_cross_visitor_depth_admin)
- Market cross visitor Event Labels (market_cross_visitor_depth_admin)
- Market cross visitor Volunteer Labels (market_cross_visitor_depth_admin)
- Market cross visitor Handover Labels (market_cross_visitor_depth_admin)
