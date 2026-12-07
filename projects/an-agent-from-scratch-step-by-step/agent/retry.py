def is_retryable(error):
    if hasattr(error, "status"):
        if error.status == 429 or error.status == 529:
            return True
    return False
