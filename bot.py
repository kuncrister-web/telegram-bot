from telegram import Update, InlineQueryResultPhoto, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, InlineQueryHandler, ContextTypes

TOKEN = "8956769102:AAGVpgmY1VtcqHKkSJJ-CR1c2iAQwPvLvkg"

async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Telegram：btc7227", url="https://t.me/btc7227")],
        [InlineKeyboardButton("Safew：mm378", url="https://sfw.bar/.safew_42A8H1_1mm81g1")],
        [InlineKeyboardButton("QQ：1547800739", url="https://ti.qq.com/friends/recall?uin=1547800739")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    results = [
        InlineQueryResultPhoto(
            id="1",
            photo_url="https://i.postimg.cc/MKyD5tqh/image.jpg",
            thumbnail_url="https://i.postimg.cc/MKyD5tqh/image.jpg",
            title="币安直开50节点 | Gate 85后台",
            description="点击发送宣传图",
            caption="🔥 币安直开50节点 | Gate 85后台直开\n\n点击下方按钮直接联系",
            reply_markup=reply_markup
        )
    ]
    await update.inline_query.answer(results, cache_time=10)

app = Application.builder().token(TOKEN).build()
app.add_handler(InlineQueryHandler(inline_query))
print("机器人已启动，不要关闭这个窗口")
app.run_polling()