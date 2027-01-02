# Salt pan visitor depth (plan/simulation)

Grand queue increment 487, v3.2176.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `salt_pan_visitor_depth_work` and `salt_pan_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_salt_pan_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real salt pan visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never enter pans, handle brine or equipment, disturb birds or take salt.

CLI: `automation-toolkit salt-pan-visitor-depth`. Example: `examples/salt_pan_visitor_depth_demo.py`.

Scenarios:
- Salt pan visitor Intake Labels (salt_pan_visitor_depth_work)
- Salt pan visitor Wayfinding Labels (salt_pan_visitor_depth_work)
- Salt pan visitor Queue Labels (salt_pan_visitor_depth_work)
- Salt pan visitor Stock Labels (salt_pan_visitor_depth_work)
- Salt pan visitor Accessibility Labels (salt_pan_visitor_depth_work)
- Salt pan visitor Activity Labels (salt_pan_visitor_depth_work)
- Salt pan visitor Maintenance Labels (salt_pan_visitor_depth_admin)
- Salt pan visitor Lost Property Labels (salt_pan_visitor_depth_admin)
- Salt pan visitor Incident Labels (salt_pan_visitor_depth_admin)
- Salt pan visitor Event Labels (salt_pan_visitor_depth_admin)
- Salt pan visitor Volunteer Labels (salt_pan_visitor_depth_admin)
- Salt pan visitor Handover Labels (salt_pan_visitor_depth_admin)
