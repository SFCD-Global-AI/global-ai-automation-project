# Allotment gardens depth (plan/simulation)

Grand queue increment 469, v3.2158.0. Plan/simulation only, experimental; nothing real has run this.

Quality/quantity standard: see QUALITY_STANDARD.md — 12 scenarios, 14 roles, 25 tests, edge cases, rollback, accessibility/language/evidence labels. Batch size is 32 increments (owner-approved 2027-01-01) while keeping this standard.

Domains `allotment_gardens_depth_work` and `allotment_gardens_depth_admin` are kept strictly apart (tested). Red tasks are professional/owner-only and never assigned: command_real_allotment_gardens_system, collect_personal_data, decide_eligibility_or_refund, repair_gas_or_electrical.

Never: command real allotment gardens system, collect personal data, decide eligibility or refund, repair gas or electrical, buy/sell/pay/send/delete; never spray chemicals, decide plot evictions or burn waste.

CLI: `automation-toolkit allotment-gardens-depth`. Example: `examples/allotment_gardens_depth_demo.py`.

Scenarios:
- Allotment gardens Intake Labels (allotment_gardens_depth_work)
- Allotment gardens Wayfinding Labels (allotment_gardens_depth_work)
- Allotment gardens Queue Labels (allotment_gardens_depth_work)
- Allotment gardens Stock Labels (allotment_gardens_depth_work)
- Allotment gardens Accessibility Labels (allotment_gardens_depth_work)
- Allotment gardens Activity Labels (allotment_gardens_depth_work)
- Allotment gardens Maintenance Labels (allotment_gardens_depth_admin)
- Allotment gardens Lost Property Labels (allotment_gardens_depth_admin)
- Allotment gardens Incident Labels (allotment_gardens_depth_admin)
- Allotment gardens Event Labels (allotment_gardens_depth_admin)
- Allotment gardens Volunteer Labels (allotment_gardens_depth_admin)
- Allotment gardens Handover Labels (allotment_gardens_depth_admin)
