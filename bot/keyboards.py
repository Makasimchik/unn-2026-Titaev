Keyboard = dict[str, list[list[dict[str, str]]]]


def make_keyboard(options: dict[str, str]) -> Keyboard:
    rows = []

    for code, title in options.items():
        button = {
            "text": title,
            "callback_data": code,
        }
        rows.append([button])

    return {"inline_keyboard": rows}
