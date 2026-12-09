def typical_person(salaries):
    if not salaries:
        raise ValueError("no one is in the room")
    s = sorted(salaries)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2