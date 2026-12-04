import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
log = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
ADMIN_ID = os.getenv("ADMIN_TELEGRAM_ID", "").strip()

TEXT = {
    "fa": {
        "welcome": "سلام! 👋 به دستیار سفر ریلی RailWChief خوش آمدی.\nزبان و بخش موردنظرت را انتخاب کن.",
        "menu": ["🚆 راهنمای سفر", "🎫 راهنمای خرید بلیت", "🗺️ مسیرهای ریلی", "🇹🇷 سفر به وان", "⚠️ قوانین سفر", "🤖 سؤال از دستیار", "🌐 English", "📩 ارتباط با مدیر"],
        "travel": "برای سفر با قطار، پیش از حرکت نام و مشخصات مسافران، ایستگاه مبدأ و مقصد، تاریخ و ساعت حرکت را روی بلیت بررسی کن. زمان حضور در ایستگاه و مقررات شرکت ریلی را هم از اطلاعات رسمی همان سفر بررسی کن.",
        "ticket": "برای خرید بلیت، مبدأ، مقصد، تاریخ و تعداد مسافران را دقیق انتخاب کن. نام و مشخصات هر مسافر باید مطابق مدرک هویتی باشد. پیش از پرداخت، تاریخ، ساعت، نوع قطار و شرایط استرداد را بررسی کن.",
        "routes": "برای دریافت راهنمای یک مسیر، نام شهر مبدأ و مقصد را بفرست. اطلاعات حرکت و توقف‌ها ممکن است تغییر کند؛ برنامه قطعی را از سامانه رسمی فروش یا شرکت ریلی بررسی کن.",
        "van": "برای سفر ریلی به وان، مدارک لازم، اعتبار گذرنامه، مقررات مرزی، برنامه حرکت و شرایط فروش بلیت را پیش از سفر از مراجع رسمی و شرکت برگزارکننده بررسی کن. برنامه قطارهای بین‌المللی ممکن است تغییر کند.",
        "rules": "قوانین بار، مدارک شناسایی، حضور در ایستگاه، استرداد و شرایط سفر کودک به نوع قطار و مقررات شرکت ریلی بستگی دارد. ملاک نهایی، شرایط درج‌شده هنگام خرید و اطلاعیه رسمی شرکت مربوط است.",
        "ask": "سؤالت را بنویس. در این نسخه پاسخ‌ها بر اساس راهنمای عمومی هستند و هنوز به سرویس هوش مصنوعی متصل نشده‌ام.",
        "contact": "برای ارتباط با مدیر، پیام خودت را همین‌جا بنویس. (در نسخه بعدی با تنظیم شناسه مدیر، پیام ارسال می‌شود.)",
        "unknown": "متوجه نشدم. لطفاً یکی از گزینه‌های منو را انتخاب کن یا /start را بزن.",
        "lang": "زبان به فارسی تغییر کرد.",
    },
    "en": {
        "welcome": "Hello! 👋 Welcome to the RailWChief rail travel assistant.\nChoose a section below.",
        "menu": ["🚆 Travel guide", "🎫 Ticket booking guide", "🗺️ Rail routes", "🇹🇷 Travel to Van", "⚠️ Travel rules", "🤖 Ask the assistant", "🌐 فارسی", "📩 Contact admin"],
        "travel": "Before travelling, check every passenger's details, origin, destination, travel date and departure time on the ticket. Confirm station arrival guidance and operator rules using official information for your journey.",
        "ticket": "When booking, carefully select origin, destination, date and passenger count. Passenger names must match their identity documents. Before payment, review the date, time, train type and refund conditions.",
        "routes": "Send the origin and destination cities to request general route guidance. Timetables and stops can change; confirm current details with the official booking service or rail operator.",
        "van": "For rail travel to Van, verify passport validity, border requirements, departure schedules and ticket conditions with official authorities and the operating company before travelling. International services may change.",
        "rules": "Baggage, ID, station arrival, refunds and child-travel rules depend on the train and operator. The final reference is the official operator information and conditions shown during booking.",
        "ask": "Type your question. This version provides general guidance and is not connected to an AI service yet.",
        "contact": "To contact the administrator, write your message here. (Admin message forwarding can be enabled in a later setup step.)",
        "unknown": "Sorry, I didn't understand. Choose a menu option or send /start.",
        "lang": "Language changed to English.",
    },
}

user_lang = {}

def keyboard(lang):
    return ReplyKeyboardMarkup(
        [[x] for x in TEXT[lang]["menu"]],
        resize_keyboard=True,
        one_time_keyboard=False,
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    lang = user_lang.get(uid, "fa")
    await update.message.reply_text(TEXT[lang]["welcome"], reply_markup=keyboard(lang))

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    msg = (update.message.text or "").strip()
    lang = user_lang.get(uid, "fa")

    if msg in ("🌐 English", "🌐 فارسی"):
        lang = "en" if msg == "🌐 English" else "fa"
        user_lang[uid] = lang
        await update.message.reply_text(TEXT[lang]["lang"], reply_markup=keyboard(lang))
        return

    mapping_fa = {
        "🚆 راهنمای سفر": "travel", "🎫 راهنمای خرید بلیت": "ticket",
        "🗺️ مسیرهای ریلی": "routes", "🇹🇷 سفر به وان": "van",
        "⚠️ قوانین سفر": "rules", "🤖 سؤال از دستیار": "ask",
        "📩 ارتباط با مدیر": "contact",
    }
    mapping_en = {
        "🚆 Travel guide": "travel", "🎫 Ticket booking guide": "ticket",
        "🗺️ Rail routes": "routes", "🇹🇷 Travel to Van": "van",
        "⚠️ Travel rules": "rules", "🤖 Ask the assistant": "ask",
        "📩 Contact admin": "contact",
    }
    key = mapping_fa.get(msg) or mapping_en.get(msg)
    if key:
        await update.message.reply_text(TEXT[lang][key], reply_markup=keyboard(lang))
        return

    if ADMIN_ID and msg and key is None:
        try:
            await context.bot.send_message(
                chat_id=int(ADMIN_ID),
                text=f"پیام جدید از کاربر {update.effective_user.full_name} (@{update.effective_user.username or 'بدون‌نام‌کاربری'})، شناسه {uid}:\n\n{msg}",
            )
            await update.message.reply_text(
                "پیامت برای مدیر ارسال شد." if lang == "fa" else "Your message was sent to the administrator.",
                reply_markup=keyboard(lang),
            )
            return
        except Exception:
            log.exception("Could not forward message to admin")

    await update.message.reply_text(TEXT[lang]["unknown"], reply_markup=keyboard(lang))

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

def main():
    if not TOKEN:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN in the service environment variables.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    log.info("RailWChiefBot is starting...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
