# Canal towpath visitor depth (plan/simulation)

Grand queue increment 499, v3.2188.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `canal_towpath_visitor_depth_work` and `canal_towpath_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_canal_towpath_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real canal towpath visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never operate locks, enter water, block towpath or decide navigation safety.

CLI: `automation-toolkit canal-towpath-visitor-depth`. Example: `examples/canal_towpath_visitor_depth_demo.py`.

Scenarios:
- Canal towpath visitor Intake Labels (canal_towpath_visitor_depth_work)
- Canal towpath visitor Wayfinding Labels (canal_towpath_visitor_depth_work)
- Canal towpath visitor Queue Labels (canal_towpath_visitor_depth_work)
- Canal towpath visitor Stock Labels (canal_towpath_visitor_depth_work)
- Canal towpath visitor Accessibility Labels (canal_towpath_visitor_depth_work)
- Canal towpath visitor Activity Labels (canal_towpath_visitor_depth_work)
- Canal towpath visitor Maintenance Labels (canal_towpath_visitor_depth_admin)
- Canal towpath visitor Lost Property Labels (canal_towpath_visitor_depth_admin)
- Canal towpath visitor Incident Labels (canal_towpath_visitor_depth_admin)
- Canal towpath visitor Event Labels (canal_towpath_visitor_depth_admin)
- Canal towpath visitor Volunteer Labels (canal_towpath_visitor_depth_admin)
- Canal towpath visitor Handover Labels (canal_towpath_visitor_depth_admin)
