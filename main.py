import asyncio
import os
import random
from qris_saweria import create_payment_qr, check_paid_status
from pyrogram import Client, filters, idle
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

HARGA = 5000
ID_CHANNEL = -1003818235181
BOT_TOKEN = "8655295569:AAHc-E5Z4R7LJfkgsGTpdQXrT1YpkvulXew"

bot = Client(name="ucok", api_id=36887487, api_hash="5468dfc6d3cd4142a0185c0ab1d6c02c", bot_token=BOT_TOKEN)


NAMA_DEPAN = [
    "cecep", "suep", "magnum", "andi", "budi", "rizki", "dimas",
    "eko", "fajar", "galih", "hafiz", "ilham", "joko", "kevin",
    "lucky", "miko", "nanda", "oki", "putra", "rafi", "surya",
    "teguh", "wahyu", "yoga", "zaki", "aditya", "bayu", "cahyo",
    "dani", "erwin", "fikri", "gilang", "hanif", "irfan", "junaidi",
    "kurniawan", "leo", "maulana", "nur", "prasetyo", "qori",
    "ramadhan", "sandi", "tono", "udin", "vicky", "yusuf", "zain"
]

NAMA_BELAKANG = [
    "official", "gaming", "store", "shop", "dev", "coder", "tech",
    "online", "group", "network", "digital", "project", "team",
    "media", "channel", "indo", "id", "xyz", "pro", "vip",
    "express", "utama", "jaya", "abadi", "mandiri", "nusantara",
    "sejahtera", "solution", "global", "creative", "studio",
    "enterprise", "corp", "center", "community", "smart",
    "bot", "hosting", "cloud", "web", "app", "service"
]


def email_random(domain="gmail.com"):
    nama = random.choice(NAMA_DEPAN)
    belakang = random.choice(NAMA_BELAKANG)
    angka = random.randint(1, 99999)

    return f"{nama}{belakang}{angka}@{domain}"

 

def bikin_qris():
    qr_string, transaction_id, qr_path  = create_payment_qr(
        "NontonVip",
        HARGA,  
        f"{email_random()}",
        "qris.png",
        False
    )
    return qr_path, transaction_id


@bot.on_message(filters.command("start") & filters.private) 
async def start_bot(client, message):
    text = F"""
    👋 Halo {message.from_user.first_name} sebelum join, klik dulu tombol dibawah, nanti muncul qris pembayaran, setelah bayar nanti link terkirim otomatis
    
    """
    await message.reply(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Munculkan QRIS", callback_data="show_qris")]]))
         
@bot.on_callback_query(filters.regex("check_status"))
async def handle_check_status(client, callback_query):
    status = check_paid_status(callback_query.data.split()[1])
    if status:
        link = await bot.create_chat_invite_link(ID_CHANNEL, member_limit=1)
        await bot.send_message(callback_query.from_user.id, f"Silahkan Join Grup VIP:\n\n {link.invite_link}")
        await callback_query.edit_message_text("Pembayaran berhasil!")
    else:
        await callback_query.answer("Anda belum melakukan pembayaran. Silakan scan QRIS dan lakukan pembayaran terlebih dahulu.", show_alert=True)



@bot.on_callback_query(filters.regex('show_qris'))
async def show_qris(client, callback_query):
    await callback_query.message.delete()
    anu, status = bikin_qris()
    await bot.send_photo(callback_query.from_user.id, anu, caption="Scan QRIS untuk donasi! Terima kasih atas dukungan Anda!", reply_markup=InlineKeyboardMarkup([
        [InlineKeyboardButton("Check Status", callback_data=f"check_status {status}")]
    ]))
    os.remove("qris.png")




@bot.on_message(filters.command('join'))
async def donasi(client, message):
    anu, status = bikin_qris()
    await message.reply_photo(anu, caption="Scan QRIS untuk donasi! Terima kasih atas dukungan Anda!", reply_markup=InlineKeyboardMarkup([
        [InlineKeyboardButton("Check Status", callback_data=f"check_status {status}")]
    ]))
    os.remove("qris.png")


async def main():
    await bot.start()
    await idle()

if __name__ == "__main__":
    print("Bot is running...")
    asyncio.get_event_loop().run_until_complete(main())