def get_pattern(name: str) -> str:
    with open(f"bot/design/messages/patterns/{name}", "r", encoding="UTF-8") as f:
        return f.read()


def add_flag_to_country(country: str) -> str:
    flag = "🏳️"
    flags = {"RU": "🇷🇺", "UZ": "🇺🇿", "TJ": "🇹🇯"}
    if country in flags:
        flag = flags[country]
    return f"{flag}{country}"
