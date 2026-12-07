def is_retryable(error):
    if hasattr(error, "status"):
        if error.status == 429 or error.status == 529:
            return True
    return False


def backoff_delay(attempt, base=0.5):
    return base * (2 ** attempt)
