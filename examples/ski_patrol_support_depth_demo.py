"""Demo: Ski patrol support depth (plan/simulation)."""
import json
import automation_ski_patrol_support_depth as m

if __name__ == "__main__":
    print(json.dumps({"catalog": m.ski_patrol_support_depth_catalog(), "sample": m._sample(), "self_check": m.run_all_tests()}, ensure_ascii=False, indent=2))
