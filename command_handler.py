def parse(cmd):
    parts = cmd.strip().split(" ")

    if cmd == "pause price":
        return ("pause", None)

    if cmd == "resume price":
        return ("resume", None)

    if parts[0] == "tick":
        return ("tick", int(parts[1]))

    if parts[0] == "add":
        return ("add", float(parts[1]))

    if parts[0] == "close":
        if len(parts) == 2 and "%" in parts[1]:
            pct = float(parts[1].replace("%", ""))
            return ("close_pct", pct)
        return ("close_all", None)

    return ("unknown", cmd)
