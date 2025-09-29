def convert_hours_to_seconds(hours):
    seconds = hours % (24 * 3600)
    hour = seconds // 3600
    seconds %= 3600
    minutes = seconds // 60
    seconds %= 60
    return f"{hour}:{minutes:02d}:{seconds:02d}"

n = 90
print(convert_hours_to_seconds(n))
