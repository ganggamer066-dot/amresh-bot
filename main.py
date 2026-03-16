import os, requests, yt_dlp, threading
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, CommandHandler, filters

# TOKEN Koyeb se uthayega
TOKEN = os.getenv('BOT_TOKEN', '8779606414:AAGyR5mWFIL5UNgAitMDy8Gj8BIyxibOP8s')
OWNER = "मिस्टर अमरेश जी"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🚀 **Amresh Bot Online!**\nOwner: {OWNER}\n\nLink bhejiye download ke liye!")

async def handle_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if "http" in text:
        msg = await update.message.reply_text("📥 Downloading...")
        try:
            ydl_opts = {'format': 'best', 'outtmpl': 'v.mp4', 'quiet': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl: ydl.download([text])
            await update.message.reply_video(video=open('v.mp4', 'rb'))
            os.remove('v.mp4')
            await msg.delete()
        except: await msg.edit_text("Error! Link check karo.")
    else:
        r = requests.get(f"https://text.pollinations.ai/{text.replace(' ', '%20')}?model=openai").text
        await update.message.reply_text(r)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_all))
    app.run_polling()
  
