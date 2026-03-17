#!/usr/bin/env python3
import math
"""
Cents Multiplier Odds Calculator
Calculates betting payouts, profits, and implied probabilities
based on cents odds and wager amounts.
"""


def calculate_odds(cents_odds: float, wager: float, payout_multiplier: float = None):
    """
    Calculate betting outcomes from cents odds and wager.

    Args:
        cents_odds: The odds expressed in cents (e.g., 23.26)
        wager: The amount wagered in dollars
        payout_multiplier: Optional override if the book applies a different multiplier
    """
    # Convert cents to decimal (e.g., 23.26 -> 0.2326)
    cents_decimal = cents_odds / 100

    # True multiplier from cents odds alone
    true_multiplier = 1 / cents_decimal

    # Use provided multiplier if given, otherwise use true multiplier
    effective_multiplier = payout_multiplier if payout_multiplier else true_multiplier

    # Payouts — ceiling round to nearest cent (matches how betting apps calculate)
    total_payout = math.ceil((wager * effective_multiplier) * 100) / 100
    net_profit = total_payout - wager

    # Probabilities
    true_implied_prob = cents_decimal * 100          # e.g., 23.26%
    book_implied_prob = (1 / effective_multiplier) * 100  # e.g., 30.3%
    house_margin = book_implied_prob - true_implied_prob

    return {
        "cents_odds": cents_odds,
        "wager": wager,
        "true_multiplier": true_multiplier,
        "effective_multiplier": effective_multiplier,
        "total_payout": total_payout,
        "net_profit": net_profit,
        "true_implied_prob": true_implied_prob,
        "book_implied_prob": book_implied_prob,
        "house_margin": house_margin,
    }


def print_results(result: dict):
    """Pretty print the calculation results."""
    print("\n" + "=" * 45)
    print("        ODDS CALCULATOR RESULTS")
    print("=" * 45)
    print(f"  Cents Odds:            {result['cents_odds']:.2f}¢")
    print(f"  Wager:                 ${result['wager']:.2f}")
    print("-" * 45)
    print(f"  True Multiplier:       {result['true_multiplier']:.4f}x")
    print(f"  Effective Multiplier:  {result['effective_multiplier']:.4f}x")
    print("-" * 45)
    print(f"  Total Payout:          ${result['total_payout']:.2f}")
    print(f"  Net Profit:            ${result['net_profit']:.2f}")
    print("-" * 45)
    print(f"  True Implied Prob:     {result['true_implied_prob']:.2f}%")
    print(f"  Book Implied Prob:     {result['book_implied_prob']:.2f}%")
    print(f"  House Margin:          {result['house_margin']:.2f}%")
    print("=" * 45 + "\n")


def interactive_mode():
    """Run the calculator interactively."""
    print("\n🎲 Cents Multiplier Odds Calculator")
    print("Type 'quit' to exit\n")

    while True:
        try:
            # Get cents odds
            raw = input("Enter cents odds (e.g., 23.26): ").strip()
            if raw.lower() == "quit":
                print("Goodbye!")
                break
            cents_odds = float(raw)

            # Get wager
            raw = input("Enter wager amount in $ (e.g., 1.00): $").strip()
            if raw.lower() == "quit":
                print("Goodbye!")
                break
            wager = float(raw)

            # Optional: known payout multiplier
            # raw = input("Enter payout multiplier if known (or press Enter to skip): ").strip()
            # payout_multiplier = float(raw) if raw and raw.lower() != "quit" else None
            payout_multiplier = None

            result = calculate_odds(cents_odds, wager, payout_multiplier)
            print_results(result)

        except ValueError:
            print("⚠️  Invalid input. Please enter numeric values.\n")
        except ZeroDivisionError:
            print("⚠️  Cents odds cannot be zero.\n")


def demo():
    """Run the example from the conversation: 23.26¢ odds, $1 wager, $3.30 payout."""
    print("\n--- Running Example: 23.26¢ odds, $1 wager, 3.30x payout ---")
    result = calculate_odds(cents_odds=23.26, wager=1.00, payout_multiplier=3.30)
    print_results(result)

    print("--- Another Example: 50¢ odds (coin flip), $5 wager ---")
    result = calculate_odds(cents_odds=50.00, wager=5.00)
    print_results(result)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    else:
        interactive_mode()