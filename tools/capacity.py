"""Homogeneous N+1 capacity estimate; standard library only."""
import argparse
import json
import math
from pathlib import Path


def finite_number(data, key, *, positive=False):
    value = data[key]
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key}: expected a number")
    if not math.isfinite(value) or value < 0 or (positive and value == 0):
        raise ValueError(f"{key}: invalid magnitude")
    return float(value)


def ratio(data, key):
    value = finite_number(data, key, positive=True)
    if value > 1:
        raise ValueError(f"{key}: expected a ratio in (0, 1]")
    return value


def estimate(data):
    hosts = data["hosts"]
    if isinstance(hosts, bool) or not isinstance(hosts, int) or hosts < 2:
        raise ValueError("hosts: at least two homogeneous hosts required")
    growth = finite_number(data, "growth_ratio")
    metrics = {}
    definitions = [
        ("cpu_core_equivalents", (hosts - 1) * finite_number(data, "cores_per_host", positive=True),
         "cpu_demand", "cpu_limit_ratio"),
        ("ram_gib", (hosts - 1) * finite_number(data, "ram_gib_per_host", positive=True),
         "ram_demand_gib", "ram_limit_ratio"),
        ("storage_gib", finite_number(data, "usable_storage_gib", positive=True),
         "storage_demand_gib", "storage_limit_ratio"),
    ]
    for name, available, demand_key, limit_key in definitions:
        demand = finite_number(data, demand_key) * (1 + growth)
        limit = available * ratio(data, limit_key)
        if not all(map(math.isfinite, (available, demand, limit))) or limit <= 0:
            raise ValueError(f"{name}: calculated capacity exceeds numeric range")
        metrics[name] = {
            "available": round(available, 2),
            "planning_limit": round(limit, 2),
            "projected_demand": round(demand, 2),
            "margin": round(limit - demand, 2),
            "within_limit": demand <= limit,
        }
    return {
        "surviving_hosts": hosts - 1,
        "metrics": metrics,
        "within_limits": all(m["within_limit"] for m in metrics.values()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = estimate(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, OverflowError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if result["within_limits"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
