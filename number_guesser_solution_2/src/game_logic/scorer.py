def decrease_score(score, penalty):
    score -= penalty
    score = max(score, 0)
    return score