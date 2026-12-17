import random

from aiogram import F, Router, types
from aiogram.filters import Command

try:
    from ..data import FACTS, PLANET_ORDER, PLANETS, QUIZ, WORLDS, PREMIUM_EMOJIS, PLANET_PHOTOS, WEIGHT_JOKES
    from ..keyboard import MAIN, planet_buttons, world_buttons, fact_button
    from ..states import AgeState, WeightState
except ImportError:
    from data import FACTS, PLANET_ORDER, PLANETS, QUIZ, WORLDS, PREMIUM_EMOJIS, PLANET_PHOTOS, WEIGHT_JOKES
    from keyboard import MAIN, planet_buttons, world_buttons, fact_button
    from states import AgeState, WeightState

router = Router()


def premium_text(text):
    entities = []

    for emoji, emoji_id in PREMIUM_EMOJIS.items():
        if emoji in text:
            index = text.index(emoji)
            entity = types.MessageEntity(
                type="custom_emoji",
                offset=len(text[:index].encode("utf-16-le")) // 2,
                length=len(emoji.encode("utf-16-le")) // 2,
                custom_emoji_id=emoji_id,
            )
            entities.append(entity)

    return text, entities


async def send(message, text, reply_markup=None):
    text, entities = premium_text(text)
    await message.answer(
        text,
        entities=entities,
        reply_markup=reply_markup,
    )


async def send_planet(message, index):
    text = card(index)
    text, entities = premium_text(text)
    await message.answer_photo(
        PLANET_PHOTOS[index - 1],
        caption=text,
        caption_entities=entities,
        reply_markup=planet_buttons(index),
    )


def card(index):
    p = get_planet(index)
    return (f"{p['emoji']} {p['name']} — Quyoshdan {index}-sayyora\n"
            f"📏 Diametri: {p['diameter']:,} km\n☀️ Quyoshdan: {p['distance']} mln km\n"
            f"🗓️ 1 yili: {p['year']}\n🔄 O'z o'qi atrofida: {p['rotation']}\n"
            f"🌙 Yo'ldoshlari: {p['moons']}\n💡 {p['fact']}").replace(",", " ")


def get_planet(index):
    planet_name = PLANET_ORDER[index - 1]
    return PLANETS[planet_name]


@router.message(Command("start"))
async def start(message, state):
    await state.clear()
    await send(message, "Salom! 🪐\n«KosmosBot» ga xush kelibsiz.\nSayyoralar, kosmik faktlar va boshqa olamlardagi vazningizni hisoblang!", reply_markup=MAIN)


@router.message(F.text == "Sayyoralar")
async def planets(message):
    await send_planet(message, 1)


@router.callback_query(F.data.startswith("planet"))
async def planet(callback: types.CallbackQuery):
    index = int(callback.data[-1])
    await callback.answer()
    await callback.message.delete()
    await send_planet(callback.message, index)


@router.callback_query(F.data.startswith("compare"))
async def compare(callback):
    index = int(callback.data[-1])
    p = get_planet(index)
    ratio = p["diameter"] / PLANETS["yer"]["diameter"]
    await callback.answer(f"{p['name']}: Yerga nisbatan {ratio:.1f}x, tortish kuchi {p['gravity']}x", show_alert=True)


@router.message(F.text == "Faktlar")
async def fact(message):
    await send(message, f"✨ Kosmik fakt\n\n{random.choice(FACTS)}", reply_markup=fact_button())


@router.callback_query(F.data == "fact_next")
async def next_fact(callback):
    await callback.answer()
    text, entities = premium_text(f"✨ Kosmik fakt\n\n{random.choice(FACTS)}")
    await callback.message.edit_text(text, entities=entities, reply_markup=fact_button())


@router.message(F.text == "Vaznim")
async def weight_start(message, state):
    await state.set_state(WeightState.weight)
    await send(message, "⚖️ Yerdagi vazningiz necha kg?\nFaqat raqam yozing (1–300).")


@router.message(WeightState.weight)
async def weight_value(message, state):
    if not message.text or not message.text.isdigit():
        await send(message, "❗ Vaznni 1 dan 300 gacha raqamda yozing.")
    else:
        kg = int(message.text)
        if kg < 1 or kg > 300:
            await send(message, "❗ Vaznni 1 dan 300 gacha raqamda yozing.")
        else:
            await state.set_state(WeightState.world)
            await send(message, f"🪐 {kg} kg — qaysi olamda tortib ko'ramiz?", reply_markup=world_buttons("weight", kg))


@router.callback_query(WeightState.world, F.data.startswith("weight:"))
async def weight_result(callback, state):
    data = callback.data.replace("weight:", "")
    world, kg = data.split(":")
    kg = int(kg)
    if world == "hammasi":
        text = "🌍 Yerda {0} kg — boshqa olamlarda:\n".format(kg) + "\n".join(f"{WORLDS[k]['emoji']} {WORLDS[k]['name']} — {kg * WORLDS[k]['gravity']:.1f} kg" for k in WORLDS)
    else:
        w = WORLDS[world]
        text = f"⚖️ Yerda: {kg} kg\n{w['emoji']} {w['form']}: {kg * w['gravity']:.1f} kg\n📐 {kg} × {w['gravity']}\n\n{random.choice(WEIGHT_JOKES)}"
    await state.clear()
    await callback.answer()
    text, entities = premium_text(text)
    await callback.message.edit_text(text, entities=entities)


@router.message(F.text == "Marsdagi yoshim")
async def age_start(message, state):
    await state.set_state(AgeState.age)
    await send(message, "🎂 Yoshingiz nechada?\nFaqat raqam yozing (1–120).")


@router.message(AgeState.age)
async def age_value(message, state):
    if not message.text or not message.text.isdigit():
        await send(message, "❗ Yoshni 1 dan 120 gacha raqamda yozing.")
    else:
        age = int(message.text)
        if age < 1 or age > 120:
            await send(message, "❗ Yoshni 1 dan 120 gacha raqamda yozing.")
        else:
            await state.clear()
            text = "🎂 Yerda: {0} yosh\n".format(age)
            text += "\n".join(f"{p['emoji']} {p['form']} — {age / p['period']:.1f} yosh" for p in PLANETS.values() if p['name'] != 'Yer')
            await send(message, text)


@router.message(F.text == "Viktorina")
async def quiz(message):
    quiz = random.choice(QUIZ)

    q = quiz[0]
    variants = quiz[1]
    answer = quiz[2]
    variantlar = ""
    for variant in variants:
        variantlar += variant + "\n"

    text = "🧠 Viktorina\n\n"
    text = text + "❓ " + q + "\n\n"
    text = text + "Variantlar:\n"
    text = text + variantlar
    text = text + "\nJavobni yozing."

    await send(message, text)


@router.message(Command("bekor"))
async def cancel(message, state):
    await state.clear()
    await send(message, "❌ Bekor qilindi.", reply_markup=MAIN)


