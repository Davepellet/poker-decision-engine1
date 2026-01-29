# backend/app/engine/preflop.py

# Poker rank order for 6+ Hold'em
RANK_ORDER = {
    "A": 14,
    "K": 13,
    "Q": 12,
    "J": 11,
    "T": 10,
    "9": 9,
    "8": 8,
    "7": 7,
    "6": 6
}

# Hand strength buckets
STRONG_HANDS = {
    "AA", "KK", "QQ", "JJ", "TT",
    "AK", "AQ", "AJ", "KQ"
}

MEDIUM_HANDS = {
    "99", "88", "77",
    "AT", "KJ", "QJ", "JT"
}


def normalize_hand(hand):
    """
    Converts ['Ah', 'Ks'] -> 'AK'
    Ensures correct poker rank ordering
    """
    r1 = hand[0][0]
    r2 = hand[1][0]

    if RANK_ORDER[r1] >= RANK_ORDER[r2]:
        return r1 + r2
    return r2 + r1


def decide_preflop(position, hand):
    """
    Simple GTO-inspired preflop decision logic
    Returns: 'raise', 'call', or 'fold'
    """
    h = normalize_hand(hand)

    # Strong hands always raise
    if h in STRONG_HANDS:
        return "raise"

    # Medium hands depend on position
    if h in MEDIUM_HANDS:
        if position in ["BTN", "CO"]:
            return "raise"
        return "call"

    # Button plays wider
    if position == "BTN":
        return "call"

    return "fold"
