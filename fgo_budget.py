FRAGMENT_PER_SQ = 7
PITY_NOT_REACHED_TIER = {1: 0.25, 2: 0.10, 3: 0.05}
PITY_REACHED_TIER = {1: 0.75, 2: 0.50, 3: 0.25}
ROLL_PER_BONUS = 10
SQ_FOR_PITY = 900
SQ_PER_ROLL = 3


def fgo_budget():
    sq = int(input("\nEnter SQ: "))
    ticket = int(input("Enter Ticket: "))
    fragment = int(input("Enter Fragment: "))
    if sq < 0 or ticket < 0 or fragment < 0:
        print("\nError: Input values cannot be negative\n")
        return

    tier = int(input("Enter Tier (0-3): "))
    if tier not in (0, 1, 2, 3):
        print("\nError: Invalid tier\n")
        return

    allowance = sq + (ticket * SQ_PER_ROLL)
    backup = fragment // FRAGMENT_PER_SQ
    total = allowance + backup
    deficit = SQ_FOR_PITY - total

    if tier == 0 and deficit <= 0:
        remaining_ticket = ticket - (SQ_FOR_PITY // SQ_PER_ROLL)
        remaining_allowance = allowance - SQ_FOR_PITY
        remaining_total = total - SQ_FOR_PITY

        print("\nServant Guaranteed")
        if remaining_ticket > 0:
            print(f"Remaining Ticket: {int(remaining_ticket)}")
        if remaining_allowance > 0:
            print(f"Remaining Allowance SQ: {int(remaining_allowance)}")
        print(f"Remaining Total SQ: {int(remaining_total)}\n")
        return
    elif tier == 0 and deficit > 0:
        print("\nServant Not Guaranteed")
        print(f"Current Total SQ: {int(total)}")
        print(f"Deficit Total SQ: {int(deficit)}\n")
        return
    else:
        if deficit <= 0:
            allocation = (total - SQ_FOR_PITY) * PITY_REACHED_TIER[tier]
        else:
            allocation = allowance * PITY_NOT_REACHED_TIER[tier]

        roll = allocation // SQ_PER_ROLL
        bonus_roll = roll // ROLL_PER_BONUS
        total_roll = roll + bonus_roll
        remainder = allocation % SQ_PER_ROLL
        remaining_ticket = ticket - total_roll
        remaining_allowance = (allowance - allocation) + remainder
        remaining_total = (total - allocation) + remainder

        print(f"\nTotal Rolls: {int(total_roll)}")
        if remaining_ticket > 0:
            print(f"Remaining Ticket: {int(remaining_ticket)}")
        if remaining_allowance > 0:
            print(f"Remaining Allowance SQ: {int(remaining_allowance)}")
        print(f"Remaining Total SQ: {int(remaining_total)}\n")


if __name__ == "__main__":
    fgo_budget()
