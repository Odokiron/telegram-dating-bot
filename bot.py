import os
import logging
from telegram import ReplyKeyboardMarkup, ReplyKeyboardRemove, Update
from telegram.ext import (
    Application,
    CommandHandler,
    ConversationHandler,
    MessageHandler,
    filters,
)

# تنظیمات لاگ
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# مراحل مکالمه
(
    NAME,
    GENDER,
    ORIENTATION,
    AGE,
    RELATIONSHIP_STATUS,
    PROVINCE,
    CITY,
    GOAL,
    HEIGHT,
    INTRO_EXTRO,
    SMOKING,
    ALCOHOL,
    EXERCISE,
    HAS_CHILDREN,
    WANTS_CHILDREN,
    HAS_PET,
    RELIGION,
    EDUCATION,
) = range(18)

# گزینه‌های پیش‌فرض (هر کدام لیستی از گزینه‌ها)
GENDER_OPTIONS = ["زن", "مرد", "نان‌باینری", "تمایلی به گفتن ندارم"]
ORIENTATION_OPTIONS = ["به زن", "به مرد", "به زن و مرد", "به نان‌باینری"]
RELATIONSHIP_OPTIONS = ["مجرد", "در رابطه"]
GOAL_OPTIONS = [
    "رابطه عاطفی",
    "ازدواج",
    "صمیمیت، بدون تعهد",
    "رابطه غیرتک‌همسری",
    "گفتگو",
    "دوست‌یابی",
]
INTRO_EXTRO_OPTIONS = ["درونگرا", "برونگرا", "میان درونگرایی و برونگرایی"]
SMOKING_OPTIONS = [
    "روزانه می‌کشم",
    "گاهی می‌کشم",
    "در موقعیت‌های خاص می‌کشم",
    "نمی‌کشم",
]
ALCOHOL_OPTIONS = [
    "روزمره می‌خورم",
    "گاهی می‌خورم",
    "در موقعیت‌های خاص می‌خورم",
    "نمی‌خورم",
]
EXERCISE_OPTIONS = [
    "منظم و روزانه",
    "منظم و چندروز یکبار",
    "گاهی",
    "ورزش نمی‌کنم",
]
HAS_CHILDREN_OPTIONS = ["فرزند دارم", "فرزند ندارم"]
WANTS_CHILDREN_OPTIONS = [
    "می‌خواهم به‌زودی فرزند داشته باشم",
    "فرزند می‌خواهم",
    "باید در موردش فکر کنم",
    "نمی‌خواهم فرزند داشته باشم",
]
HAS_PET_OPTIONS = [
    "بله، سگ",
    "بله، گربه",
    "بله، گربه و سگ",
    "بله، پرنده",
    "نه، اما دوست دارم",
    "نه، پت دوست ندارم",
]
RELIGION_OPTIONS = [
    "مسلمان",
    "یهودی",
    "مسیحی",
    "بودایی",
    "مندایی",
    "زرتشتی",
    "پاستافاریانیست",
    "خداناباور",
    "ندانم‌گرا",
    "دیگر مذاهب",
]
EDUCATION_OPTIONS = ["پیش از دانشگاه", "دانشگاه، تا کارشناسی ارشد", "دانشگاه، دکتری"]

# دیکشنری برای ذخیره داده‌های کاربر (در حالت واقعی باید از دیتابیس استفاده کنی)
user_data = {}

# ---------- توابع اصلی ----------
async def start(update: Update, context):
    """شروع بات و ورود به مرحله اول (نام)"""
    await update.message.reply_text(
        "سلام! خوش اومدی به بات دوستیابی.\n"
        "برای تکمیل پروفایل، لطفاً نامت رو بنویس:"
    )
    return NAME

async def get_name(update: Update, context):
    """ذخیره نام و رفتن به مرحله جنسیت"""
    user_data[update.effective_user.id] = {"name": update.message.text}
    reply_keyboard = [GENDER_OPTIONS]
    await update.message.reply_text(
        "جنسیتت چیه؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return GENDER

async def get_gender(update: Update, context):
    """ذخیره جنسیت و رفتن به مرحله گرایش"""
    user_data[update.effective_user.id]["gender"] = update.message.text
    reply_keyboard = [ORIENTATION_OPTIONS]
    await update.message.reply_text(
        "گرایشت چیه؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return ORIENTATION

async def get_orientation(update: Update, context):
    """ذخیره گرایش و رفتن به مرحله سن"""
    user_data[update.effective_user.id]["orientation"] = update.message.text
    await update.message.reply_text(
        "سن‌ت چنده؟ (عدد وارد کن)",
        reply_markup=ReplyKeyboardRemove(),
    )
    return AGE

async def get_age(update: Update, context):
    """ذخیره سن و رفتن به مرحله وضعیت رابطه"""
    try:
        age = int(update.message.text)
        if age < 18 or age > 120:
            await update.message.reply_text("لطفاً سن معتبر (بین ۱۸ تا ۱۲۰) وارد کن.")
            return AGE
    except ValueError:
        await update.message.reply_text("لطفاً عدد وارد کن.")
        return AGE
    user_data[update.effective_user.id]["age"] = age
    reply_keyboard = [RELATIONSHIP_OPTIONS]
    await update.message.reply_text(
        "وضعیت رابطه‌ات چیه؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return RELATIONSHIP_STATUS

async def get_relationship_status(update: Update, context):
    """ذخیره وضعیت رابطه و رفتن به مرحله استان"""
    user_data[update.effective_user.id]["relationship_status"] = update.message.text
    await update.message.reply_text(
        "استان محل سکونتت چیه؟ (مثلاً: تهران)",
        reply_markup=ReplyKeyboardRemove(),
    )
    return PROVINCE

async def get_province(update: Update, context):
    """ذخیره استان و رفتن به مرحله شهر"""
    user_data[update.effective_user.id]["province"] = update.message.text
    await update.message.reply_text("شهر محل سکونتت چیه؟ (مثلاً: تهران)")
    return CITY

async def get_city(update: Update, context):
    """ذخیره شهر و رفتن به مرحله هدف آشنایی"""
    user_data[update.effective_user.id]["city"] = update.message.text
    reply_keyboard = [GOAL_OPTIONS]
    await update.message.reply_text(
        "هدف‌ت از آشنایی چیه؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return GOAL

async def get_goal(update: Update, context):
    """ذخیره هدف و رفتن به مرحله قد"""
    user_data[update.effective_user.id]["goal"] = update.message.text
    await update.message.reply_text(
        "قدت چنده؟ (سانتی‌متر، مثلاً ۱۷۵)",
        reply_markup=ReplyKeyboardRemove(),
    )
    return HEIGHT

async def get_height(update: Update, context):
    """ذخیره قد و رفتن به مرحله درونگرا/برونگرا"""
    try:
        height = int(update.message.text)
        if height < 100 or height > 250:
            await update.message.reply_text("لطفاً قد معتبر (بین ۱۰۰ تا ۲۵۰ سانت) وارد کن.")
            return HEIGHT
    except ValueError:
        await update.message.reply_text("لطفاً عدد وارد کن.")
        return HEIGHT
    user_data[update.effective_user.id]["height"] = height
    reply_keyboard = [INTRO_EXTRO_OPTIONS]
    await update.message.reply_text(
        "درونگرایی/برونگرایی‌ت چطوره؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return INTRO_EXTRO

async def get_intro_extro(update: Update, context):
    """ذخیره درونگرا/برونگرا و رفتن به مرحله سیگار"""
    user_data[update.effective_user.id]["intro_extro"] = update.message.text
    reply_keyboard = [SMOKING_OPTIONS]
    await update.message.reply_text(
        "سیگار می‌کشی؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return SMOKING

async def get_smoking(update: Update, context):
    """ذخیره سیگار و رفتن به مرحله الکل"""
    user_data[update.effective_user.id]["smoking"] = update.message.text
    reply_keyboard = [ALCOHOL_OPTIONS]
    await update.message.reply_text(
        "الکل می‌خوری؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return ALCOHOL

async def get_alcohol(update: Update, context):
    """ذخیره الکل و رفتن به مرحله ورزش"""
    user_data[update.effective_user.id]["alcohol"] = update.message.text
    reply_keyboard = [EXERCISE_OPTIONS]
    await update.message.reply_text(
        "ورزش می‌کنی؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return EXERCISE

async def get_exercise(update: Update, context):
    """ذخیره ورزش و رفتن به مرحله فرزندداری"""
    user_data[update.effective_user.id]["exercise"] = update.message.text
    reply_keyboard = [HAS_CHILDREN_OPTIONS]
    await update.message.reply_text(
        "فرزند داری؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return HAS_CHILDREN

async def get_has_children(update: Update, context):
    """ذخیره فرزندداری و رفتن به مرحله تمایل به فرزند"""
    user_data[update.effective_user.id]["has_children"] = update.message.text
    reply_keyboard = [WANTS_CHILDREN_OPTIONS]
    await update.message.reply_text(
        "فرزند می‌خوای داشته باشی یا نه؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return WANTS_CHILDREN

async def get_wants_children(update: Update, context):
    """ذخیره تمایل به فرزند و رفتن به مرحله پت"""
    user_data[update.effective_user.id]["wants_children"] = update.message.text
    reply_keyboard = [HAS_PET_OPTIONS]
    await update.message.reply_text(
        "پت (حیوان خانگی) داری؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return HAS_PET

async def get_has_pet(update: Update, context):
    """ذخیره پت و رفتن به مرحله مذهب"""
    user_data[update.effective_user.id]["has_pet"] = update.message.text
    reply_keyboard = [RELIGION_OPTIONS]
    await update.message.reply_text(
        "مذهبت چیه؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return RELIGION

async def get_religion(update: Update, context):
    """ذخیره مذهب و رفتن به مرحله تحصیلات"""
    user_data[update.effective_user.id]["religion"] = update.message.text
    reply_keyboard = [EDUCATION_OPTIONS]
    await update.message.reply_text(
        "تحصیلاتت چیه؟",
        reply_markup=ReplyKeyboardMarkup(
            reply_keyboard, one_time_keyboard=True, resize_keyboard=True
        ),
    )
    return EDUCATION

async def get_education(update: Update, context):
    """ذخیره تحصیلات و پایان پروفایل"""
    user_data[update.effective_user.id]["education"] = update.message.text
    # خلاصه پروفایل
    profile = user_data[update.effective_user.id]
    summary = (
        f"✅ پروفایل تکمیل شد!\n\n"
        f"نام: {profile.get('name', '—')}\n"
        f"جنسیت: {profile.get('gender', '—')}\n"
        f"گرایش: {profile.get('orientation', '—')}\n"
        f"سن: {profile.get('age', '—')}\n"
        f"وضعیت رابطه: {profile.get('relationship_status', '—')}\n"
        f"استان: {profile.get('province', '—')}\n"
        f"شهر: {profile.get('city', '—')}\n"
        f"هدف آشنایی: {profile.get('goal', '—')}\n"
        f"قد: {profile.get('height', '—')} سانت\n"
        f"درونگرا/برونگرا: {profile.get('intro_extro', '—')}\n"
        f"سیگار: {profile.get('smoking', '—')}\n"
        f"الکل: {profile.get('alcohol', '—')}\n"
        f"ورزش: {profile.get('exercise', '—')}\n"
        f"فرزند داری: {profile.get('has_children', '—')}\n"
        f"تمایل به فرزند: {profile.get('wants_children', '—')}\n"
        f"پت: {profile.get('has_pet', '—')}\n"
        f"مذهب: {profile.get('religion', '—')}\n"
        f"تحصیلات: {profile.get('education', '—')}\n"
    )
    await update.message.reply_text(
        summary,
        reply_markup=ReplyKeyboardRemove(),
    )
    return ConversationHandler.END

async def cancel(update: Update, context):
    """لغو مکالمه"""
    await update.message.reply_text(
        "پروفایل‌سازی لغو شد.", reply_markup=ReplyKeyboardRemove()
    )
    return ConversationHandler.END

# ---------- تابع اصلی ----------
def main():
    """اجرای بات"""
    # خواندن توکن از متغیر محیطی (در Codespaces از Secrets می‌آید)
    token = os.environ.get("BOT_TOKEN")
    if not token:
        logger.error("توکن بات یافت نشد. لطفاً متغیر محیطی BOT_TOKEN را تنظیم کنید.")
        return

    # ساخت Application
    application = Application.builder().token(token).build()

    # تعریف ConversationHandler
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            GENDER: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_gender)],
            ORIENTATION: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_orientation)],
            AGE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_age)],
            RELATIONSHIP_STATUS: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_relationship_status)],
            PROVINCE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_province)],
            CITY: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_city)],
            GOAL: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_goal)],
            HEIGHT: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_height)],
            INTRO_EXTRO: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_intro_extro)],
            SMOKING: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_smoking)],
            ALCOHOL: [MessageHandler
