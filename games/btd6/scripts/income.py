"""What farms really brought in a game: cash that came in, less what the bloons and the round bonuses pay.

  uv run python games/btd6/scripts/income.py [FOLDER]     a game of the live player (data/btd6/live/<time>-<map>); the newest one without a name

Income of a stretch = the cash at its end, less the cash at its start, plus what was spent and less what was sold in between, read off the log (upgrades by the price list).
Single rounds wobble, because a round's bonus lands a moment after its end; stretches of ten are good to a few percent.
Upgrades are counted at the list price: beside a discount Village (0-0-1, 0-0-2) they cost up to 15% less, and that shows up here as income."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from btd6.paths import LIVE
from btd6.live.board import Prices, Tower

ROOT = Path(__file__).resolve().parent.parent


def table(folder: Path) -> list[dict]:
    """One row per finished round: what came in, and what popping everything pays (on Alternate Bloons Rounds its own list)."""
    log = [json.loads(line) for line in (folder / "log.jsonl").read_text().splitlines()]
    mode = next((x.get("mode") for x in log if x["kind"] == "start"), "standard")
    rounds = json.loads((ROOT / "memory/semantic" / ("rounds-abr.json" if mode == "abr" else "rounds.json")).read_text())
    rounds = rounds if isinstance(rounds, list) else rounds["rounds"]
    pays = {r["round"]: r["cash_earned"] for r in rounds if r.get("cash_earned")}
    hard = next((x.get("difficulty") for x in log if x["kind"] == "start"), "hard")
    prices = Prices(ROOT / "memory/semantic/towers.json", hard, ROOT / "memory/accounts/apple-arcade-plus/prices.json")
    towers: dict[str, Tower] = {}
    out, cash, moved = [], None, 0
    for x in log:
        if x["kind"] == "look" and cash is None and "cash $" in x["text"]:
            cash = int(x["text"].split("cash $")[1].split(",  ")[0].split(", lives")[0].replace(",", ""))
        elif x["kind"] == "order":
            e = x.get("evidence") or {}
            new, now = re.match(r"placed as (\w+) at", x.get("note") or ""), re.match(r"(\w+) is now (\d)-(\d)-(\d)", x.get("note") or "")
            if new:
                towers[new[1]] = Tower(new[1], new[1].rstrip("0123456789"), 0, 0)
            if now and now[1] in towers:  # an upgrade's cash is not in the log: take the list price
                t = towers[now[1]]
                before, t.tiers = prices.paid(t), [int(now[i]) for i in (2, 3, 4)]
                moved += prices.paid(t) - before
            elif e.get("cash_before") is not None and e.get("cash_after") is not None:
                moved += e["cash_before"] - e["cash_after"]
        elif x["kind"] == "round" and x.get("cash") is not None:
            if cash is not None:
                out.append({"round": x["round"], "in": x["cash"] - cash + moved, "pops": pays.get(x["round"], 0), "cash": x["cash"], "lives": x["lives"]})
            cash, moved = x["cash"], 0
    return out


def main(argv: list[str]) -> int:
    folder = Path(argv[0]) if argv else sorted(LIVE.glob("2*-*"))[-1]
    rows = table(folder)
    print(f"{folder.name}: rounds, came in, of that not from bloons")
    for i in range(0, len(rows), 5):
        part = rows[i : i + 5]
        came, pops = sum(r["in"] for r in part), sum(r["pops"] for r in part)
        print(f"  {part[0]['round']:>3} to {part[-1]['round']:<3} ${came:>7,}   {came - pops:>+7,}   ({(came - pops) / len(part):+,.0f} a round)")
    print(f"  all        ${sum(r['in'] for r in rows):>7,}   {sum(r['in'] - r['pops'] for r in rows):>+7,}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
