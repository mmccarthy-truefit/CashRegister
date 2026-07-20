import random

# Denomination tables per locale, sorted largest-to-smallest.
# To add a new locale, add an entry here — no other changes required.
LOCALES = {
    'en-US': [
        (10000, 'hundred dollar bill', 'hundred dollar bills'),
        ( 5000, 'fifty dollar bill',   'fifty dollar bills'),
        ( 2000, 'twenty dollar bill',  'twenty dollar bills'),
        ( 1000, 'ten dollar bill',     'ten dollar bills'),
        (  500, 'five dollar bill',    'five dollar bills'),
        (  100, 'dollar',              'dollars'),
        (   25, 'quarter',             'quarters'),
        (   10, 'dime',                'dimes'),
        (    5, 'nickel',              'nickels'),
        (    1, 'penny',               'pennies'),
    ],
    'en-GB': [
        ( 5000, 'fifty pound note',  'fifty pound notes'),
        ( 2000, 'twenty pound note', 'twenty pound notes'),
        ( 1000, 'ten pound note',    'ten pound notes'),
        (  500, 'five pound note',   'five pound notes'),
        (  200, 'two pound coin',    'two pound coins'),
        (  100, 'pound',             'pounds'),
        (   50, '50p coin',          '50p coins'),
        (   20, '20p coin',          '20p coins'),
        (   10, '10p coin',          '10p coins'),
        (    5, '5p coin',           '5p coins'),
        (    2, '2p coin',           '2p coins'),
        (    1, '1p coin',           '1p coins'),
    ],
    'fr-FR': [
        (20000, '200 euro note', '200 euro notes'),
        (10000, '100 euro note', '100 euro notes'),
        ( 5000, '50 euro note',  '50 euro notes'),
        ( 2000, '20 euro note',  '20 euro notes'),
        ( 1000, '10 euro note',  '10 euro notes'),
        (  500, '5 euro note',   '5 euro notes'),
        (  200, '2 euro coin',   '2 euro coins'),
        (  100, '1 euro coin',   '1 euro coins'),
        (   50, '50 cent coin',  '50 cent coins'),
        (   20, '20 cent coin',  '20 cent coins'),
        (   10, '10 cent coin',  '10 cent coins'),
        (    5, '5 cent coin',   '5 cent coins'),
        (    2, '2 cent coin',   '2 cent coins'),
        (    1, '1 cent coin',   '1 cent coins'),
    ],
}


def _label(denom, count):
    return f"{count} {denom[1] if count == 1 else denom[2]}"


def min_change(cents, denoms):
    """Greedy minimum-denomination change (optimal for standard coin systems)."""
    parts = []
    remaining = cents
    for d in denoms:
        if remaining >= d[0]:
            count = remaining // d[0]
            remaining -= count * d[0]
            parts.append(_label(d, count))
    return ','.join(parts)


def random_change(cents, denoms):
    """Shuffled-denomination change — correct total, random ordering."""
    parts = []
    remaining = cents
    for d in random.sample(denoms, len(denoms)):
        if remaining >= d[0]:
            count = remaining // d[0]
            remaining -= count * d[0]
            parts.append(_label(d, count))
    return ','.join(parts)


def process_line(line, denoms, divisor, mode):
    parts = line.strip().split(',')
    if len(parts) != 2:
        return f'ERROR: invalid line "{line}"'

    try:
        owed_cents = round(float(parts[0]) * 100)
        paid_cents = round(float(parts[1]) * 100)
    except ValueError:
        return f'ERROR: invalid numbers in "{line}"'

    if paid_cents < owed_cents:
        return 'ERROR: amount paid is less than amount owed'

    change = paid_cents - owed_cents
    if change == 0:
        base = 'No change'
        return base if mode == 'simple' else f'{line.strip()} → {base}'

    use_random = owed_cents % divisor == 0
    change_str = random_change(change, denoms) if use_random else min_change(change, denoms)

    if mode == 'verbose':
        strategy = 'random' if use_random else 'minimum'
        return f'{line.strip()} → [{strategy}] {change_str}'
    return change_str
