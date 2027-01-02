# Lock keeper visitor depth (plan/simulation)

Grand queue increment 500, v3.2189.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `lock_keeper_visitor_depth_work` and `lock_keeper_visitor_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_lock_keeper_visitor_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real lock keeper visitor system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never operate lock gates or paddles, enter chambers or direct boats.

CLI: `automation-toolkit lock-keeper-visitor-depth`. Example: `examples/lock_keeper_visitor_depth_demo.py`.

Scenarios:
- Lock keeper visitor Intake Labels (lock_keeper_visitor_depth_work)
- Lock keeper visitor Wayfinding Labels (lock_keeper_visitor_depth_work)
- Lock keeper visitor Queue Labels (lock_keeper_visitor_depth_work)
- Lock keeper visitor Stock Labels (lock_keeper_visitor_depth_work)
- Lock keeper visitor Accessibility Labels (lock_keeper_visitor_depth_work)
- Lock keeper visitor Activity Labels (lock_keeper_visitor_depth_work)
- Lock keeper visitor Maintenance Labels (lock_keeper_visitor_depth_admin)
- Lock keeper visitor Lost Property Labels (lock_keeper_visitor_depth_admin)
- Lock keeper visitor Incident Labels (lock_keeper_visitor_depth_admin)
- Lock keeper visitor Event Labels (lock_keeper_visitor_depth_admin)
- Lock keeper visitor Volunteer Labels (lock_keeper_visitor_depth_admin)
- Lock keeper visitor Handover Labels (lock_keeper_visitor_depth_admin)
