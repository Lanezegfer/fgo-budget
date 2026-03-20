# Fate/Grand Order Budget

A CLI tool for the mobile game Fate/Grand Order to budget in-game resources used
in the summoning.

## Requirement

- Python 3.6+

## Usage

### Currency Input

1. Saint Quartz
2. Ticket
3. Fragment

#### Currency Conversion

- **Ticket** = 3 Saint Quartz
- **Saint Quartz** = 7 Fragment

#### Budget Calculation

- **Allowance** = Saint Quartz + Ticket
- **Backup** = Fragment
- **Total** = Allowance + Backup

### Tier Input

| Tier | Description   | Pity Not Reached |   Pity Reached   |
| :--: | ------------- | :--------------: | :--------------: |
|  0   | Top Priority  |      Total       |      Total       |
|  1   | High Priority | 25% of Allowance | 75% of Allowance |
|  2   | Mid Priority  | 10% of Allowance | 50% of Allowance |
|  3   | Low Priority  | 5% of Allowance  | 25% of Allowance |

## License

This project is licensed under the [MIT License](LICENSE.txt).
