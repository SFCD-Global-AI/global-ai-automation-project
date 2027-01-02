"""Demo: Beaver wetland visitor depth (plan/simulation)."""
import json
import automation_beaver_wetland_visitor_depth as m

if __name__ == "__main__":
    print(json.dumps({"catalog": m.beaver_wetland_visitor_depth_catalog(), "sample": m._sample(), "self_check": m.run_all_tests()}, ensure_ascii=False, indent=2))
