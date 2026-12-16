from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
try:
    from .data import PLANET_ORDER, PLANETS, WORLD_ORDER, WORLDS, PREMIUM_EMOJIS
except ImportError:
    from data import PLANET_ORDER, PLANETS, WORLD_ORDER, WORLDS, PREMIUM_EMOJIS

MAIN = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Sayyoralar", icon_custom_emoji_id=PREMIUM_EMOJIS["🪐"]), KeyboardButton(text="Faktlar", icon_custom_emoji_id=PREMIUM_EMOJIS["✨"])],
    [KeyboardButton(text="Viktorina", icon_custom_emoji_id=PREMIUM_EMOJIS["🧠"]), KeyboardButton(text="Vaznim", icon_custom_emoji_id=PREMIUM_EMOJIS["⚖️"])],
    [KeyboardButton(text="Marsdagi yoshim", icon_custom_emoji_id=PREMIUM_EMOJIS["🎂"])],
], resize_keyboard=True)


def planet_buttons(index):
    prev_i = 8 if index == 1 else index - 1
    next_i = 1 if index == 8 else index + 1
    planet = PLANETS[PLANET_ORDER[index - 1]]
    nasa_url = f"https://science.nasa.gov/planets/{planet['nasa']}/"
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Oldingi", icon_custom_emoji_id=PREMIUM_EMOJIS["⬅️"], callback_data=f"planet_{prev_i}"), InlineKeyboardButton(text=f"{index}/8", callback_data="noop"), InlineKeyboardButton(text="Keyingi", icon_custom_emoji_id=PREMIUM_EMOJIS["➡️"], callback_data=f"planet_{next_i}")],
        [InlineKeyboardButton(text="Yerga nisbatan", icon_custom_emoji_id=PREMIUM_EMOJIS["📐"], callback_data=f"compare_{index}"), InlineKeyboardButton(text="NASA", icon_custom_emoji_id=PREMIUM_EMOJIS["🔗"], url=nasa_url)],
    ])


def world_buttons(prefix, kg):
    rows = []
    row = []
    for key in WORLD_ORDER:
        value = f"{prefix}:{key}:{kg}"
        row.append(InlineKeyboardButton(text=WORLDS[key]['name'], icon_custom_emoji_id=PREMIUM_EMOJIS.get(WORLDS[key]['emoji']), callback_data=value))
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append([InlineKeyboardButton(text="Hammasi", icon_custom_emoji_id=PREMIUM_EMOJIS["🌍"], callback_data=f"{prefix}:hammasi:{kg}")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def fact_button():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Yana boshqa fakt", icon_custom_emoji_id=PREMIUM_EMOJIS["✨"], callback_data="fact_next")]
    ])
