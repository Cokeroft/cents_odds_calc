#!/usr/bin/env python3
import math
"""
Parlay Odds Calculator
Calculates combined parlay payouts from multiple legs using cents odds.
"""


def calculate_parlay(legs: list[dict], wager: float):
    """
    Calculate parlay payout from multiple legs.

    Args:
        legs: List of dicts with 'cents_odds' and optional 'payout_multiplier'
        wager: Total amount wagered on the parlay
    """
    leg_results = []
    combined_multiplier = 1.0

    for i, leg in enumerate(legs):
        cents_odds = leg["cents_odds"]
        cents_decimal = cents_odds / 100
        true_multiplier = 1 / cents_decimal
        effective_multiplier = leg.get("payout_multiplier") or true_multiplier

        combined_multiplier *= effective_multiplier

        leg_results.append({
            "leg_num": i + 1,
            "cents_odds": cents_odds,
            "true_multiplier": true_multiplier,
            "effective_multiplier": effective_multiplier,
            "implied_prob": cents_decimal * 100,
        })

    # Combined implied probability (multiply all individual probs)
    combined_true_prob = math.prod(
        leg["implied_prob"] / 100 for leg in leg_results
    ) * 100

    book_implied_prob = (1 / combined_multiplier) * 100

    # Payout — ceiling round to nearest cent
    total_payout = math.ceil((wager * combined_multiplier) * 100) / 100
    net_profit = total_payout - wager

    return {
        "legs": leg_results,
        "wager": wager,
        "combined_multiplier": combined_multiplier,
        "total_payout": total_payout,
        "net_profit": net_profit,
        "combined_true_prob": combined_true_prob,
        "book_implied_prob": book_implied_prob,
    }


def print_parlay_results(result: dict):
    """Pretty print parlay results."""
    print("\n" + "=" * 50)
    print("           PARLAY CALCULATOR RESULTS")
    print("=" * 50)

    for leg in result["legs"]:
        print(f"  Leg {leg['leg_num']}:  {leg['cents_odds']:.2f}¢  "
              f"({leg['effective_multiplier']:.4f}x)  "
              f"~{leg['implied_prob']:.2f}% chance")

    print("-" * 50)
    print(f"  Wager:                  ${result['wager']:.2f}")
    print(f"  Combined Multiplier:    {result['combined_multiplier']:.4f}x")
    print("-" * 50)
    print(f"  Total Payout:           ${result['total_payout']:.2f}")
    print(f"  Net Profit:             ${result['net_profit']:.2f}")
    print("-" * 50)
    print(f"  True Combined Prob:     {result['combined_true_prob']:.4f}%")
    print(f"  Book Implied Prob:      {result['book_implied_prob']:.2f}%")
    print("=" * 50 + "\n")


def interactive_mode():
    """Run the parlay calculator interactively."""
    print("\n🎲 Parlay Odds Calculator")
    print("Type 'quit' at any time to exit\n")

    while True:
        legs = []

        # Get number of legs
        try:
            raw = input("How many legs in your parlay? ").strip()
            if raw.lower() == "quit":
                print("Goodbye!")
                break
            num_legs = int(raw)
            if num_legs < 2:
                print("⚠️  A parlay requires at least 2 legs.\n")
                continue
        except ValueError:
            print("⚠️  Please enter a valid number.\n")
            continue

        # Get each leg
        valid = True
        for i in range(num_legs):
            print(f"\n  -- Leg {i + 1} --")
            try:
                raw = input(f"  Cents odds: ").strip()
                if raw.lower() == "quit":
                    print("Goodbye!")
                    return
                cents_odds = float(raw)

                raw = input(f"  Payout multiplier if known (or press Enter to skip): ").strip()
                payout_multiplier = float(raw) if raw and raw.lower() != "quit" else None

                legs.append({"cents_odds": cents_odds, "payout_multiplier": payout_multiplier})

            except ValueError:
                print("⚠️  Invalid input. Starting over.\n")
                valid = False
                break

        if not valid:
            continue

        # Get wager
        try:
            raw = input("\nEnter total wager amount: $").strip()
            if raw.lower() == "quit":
                print("Goodbye!")
                break
            wager = float(raw)
        except ValueError:
            print("⚠️  Invalid wager. Starting over.\n")
            continue

        result = calculate_parlay(legs, wager)
        print_parlay_results(result)

        again = input("Calculate another parlay? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break
        print()


def demo():
    """Demo: 3-leg parlay at 23.26¢, 40¢, 55¢ with a $5 wager."""
    print("\n--- Demo: 3-leg parlay, $5 wager ---")
    legs = [
        {"cents_odds": 23.26, "payout_multiplier": 3.30},
        {"cents_odds": 40.00},
        {"cents_odds": 55.00},
    ]
    result = calculate_parlay(legs, wager=5.00)
    print_parlay_results(result)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    else:
        interactive_mode()
