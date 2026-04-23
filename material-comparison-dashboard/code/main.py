#!/usr/bin/env python3
"""
main.py — Material Comparison Dashboard CLI

Usage:
  python main.py --materials "6061-T6 Aluminum" "AISI 4340 Steel" "CFRP — Unidirectional"
  python main.py --list
  python main.py --category Aluminum
  python main.py --rank specific_strength
"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from material_db import MATERIALS, list_materials, list_categories, get_by_category
from compare import print_table, radar_chart, specific_strength, specific_stiffness

def rank_materials(criterion, top_n=10):
    fn = {
        "specific_strength":  specific_strength,
        "specific_stiffness": specific_stiffness,
        "cost":               lambda m: -m["cost_per_kg"],
        "uts":                lambda m: m["UTS"],
        "machinability":      lambda m: m["machinability"],
    }.get(criterion)
    if not fn:
        print(f"Unknown criterion: {criterion}"); return

    ranked = sorted(MATERIALS.items(), key=lambda kv: fn(kv[1]), reverse=True)[:top_n]
    print(f"\nTop {top_n} — {criterion.replace('_',' ').title()}")
    print("─" * 55)
    for i, (name, mat) in enumerate(ranked, 1):
        val = abs(fn(mat))
        bar = "█" * int(val / max(abs(fn(m)) for _, m in ranked) * 30)
        print(f"{i:2}. {name:<30}  {val:>10.1f}  {bar}")

def main():
    parser = argparse.ArgumentParser(description="Material Comparison Dashboard")
    parser.add_argument("--materials", nargs="+", help="Materials to compare")
    parser.add_argument("--list",      action="store_true", help="List all materials")
    parser.add_argument("--category",  help="Filter by category")
    parser.add_argument("--rank",      help="Rank by: specific_strength, specific_stiffness, cost, uts, machinability")
    parser.add_argument("--chart",     action="store_true", help="Generate radar chart")
    parser.add_argument("--out",       default="radar.png", help="Chart output filename")
    args = parser.parse_args()

    if args.list:
        cats = {}
        for name, mat in MATERIALS.items():
            cats.setdefault(mat["category"], []).append(name)
        for cat, names in sorted(cats.items()):
            print(f"\n{cat}")
            for n in sorted(names):
                print(f"  • {n}")
        return

    if args.category:
        names = list(get_by_category(args.category).keys())
        if not names:
            print(f"No materials found in category: {args.category}")
            print(f"Available: {', '.join(list_categories())}"); return
        print(f"\n── Category: {args.category} ──")
        print_table(names)
        if args.chart: radar_chart(names, args.out)
        return

    if args.rank:
        rank_materials(args.rank)
        return

    if args.materials:
        print_table(args.materials)
        if args.chart: radar_chart(args.materials, args.out)
        return

    # Default demo
    demo = ["6061-T6 Aluminum", "AISI 4340 Steel",
            "Ti-6Al-4V (Grade 5)", "CFRP — Unidirectional", "Nylon 6/6 (PA66)"]
    print("\n── Material Comparison Dashboard (demo) ──")
    print_table(demo)
    rank_materials("specific_strength")

if __name__ == "__main__":
    main()
