# KosmosBot

Bu bot sayyoralar haqida ma'lumot beradi. Bot `Python` va `aiogram 3` bilan yozilgan.

## Bot nimalar qila oladi?

- 8 ta sayyora haqida ma'lumot ko'rsatadi
- Sayyora rasmini chiqaradi
- NASA sahifasiga link beradi
- Sayyorani Yer bilan solishtiradi
- Boshqa sayyoradagi vaznni hisoblaydi
- Boshqa sayyoralardagi yoshni hisoblaydi
- Random kosmik fakt chiqaradi
- Viktorina ko'rsatadi
- Premium emoji va premium tugmalardan foydalanadi

## Ishga tushirish

1. Loyihani yuklab oling:

```bash
git clone https://github.com/Dilshodbek-Ilhomov/KosmosBot.git
cd KosmosBot
```

2. Kerakli paketlarni o'rnating:

```bash
pip install -r requirements.txt
```

3. `.env` fayl oching va bot tokenini yozing:

```env
BOT_TOKEN=bot_tokeningiz
```

4. Botni ishga tushiring:

```bash
python main.py
```

## Fayllar

```text
main.py          - botni ishga tushiradi
data.py          - sayyoralar, faktlar va emoji ID'lari
keyboard.py      - reply va inline tugmalar
states.py        - vazn va yosh holatlari
handler/start.py - botning asosiy ishlari
.env             - bot tokeni
```

## Buyruqlar

```text
/start  - botni boshlash
/bekor  - joriy amalni bekor qilish
```

## Eslatma

`.env` faylni GitHub'ga yuklamang. Tokenni hech kimga yubormang.
