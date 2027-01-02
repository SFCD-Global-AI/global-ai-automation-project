# Demo feedback link depth (plan/simulation)

Grand queue increment 481, v3.2170.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `demo_feedback_link_depth_work` and `demo_feedback_link_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_demo_feedback_link_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real demo feedback link system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never auto-send feedback, post on behalf of tester, collect personal data or hide the destination; link only opens issue #4 for the tester to review and send themselves.

CLI: `automation-toolkit demo-feedback-link-depth`. Example: `examples/demo_feedback_link_depth_demo.py`.

Scenarios:
- Demo feedback link Intake Labels (demo_feedback_link_depth_work)
- Demo feedback link Wayfinding Labels (demo_feedback_link_depth_work)
- Demo feedback link Queue Labels (demo_feedback_link_depth_work)
- Demo feedback link Stock Labels (demo_feedback_link_depth_work)
- Demo feedback link Accessibility Labels (demo_feedback_link_depth_work)
- Demo feedback link Activity Labels (demo_feedback_link_depth_work)
- Demo feedback link Maintenance Labels (demo_feedback_link_depth_admin)
- Demo feedback link Lost Property Labels (demo_feedback_link_depth_admin)
- Demo feedback link Incident Labels (demo_feedback_link_depth_admin)
- Demo feedback link Event Labels (demo_feedback_link_depth_admin)
- Demo feedback link Volunteer Labels (demo_feedback_link_depth_admin)
- Demo feedback link Handover Labels (demo_feedback_link_depth_admin)
