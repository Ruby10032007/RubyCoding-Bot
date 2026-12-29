import os
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# Bot Token
TOKEN = "9105820814:AAFxAdPeC_lkZrXB53P-yx_WaFs6R_2Ad3g"


# Start Command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hello! Welcome to SonuRuby Bot 🤖\n\n"
        "I am your personal coding assistant.\n"
        "Let's learn coding together! 💻\n\n"
        "Type /help to explore my commands."
    )


# Help Command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 SonuRuby Commands:\n\n"
        "/start - Start the bot\n"
        "/help - Show all commands\n"
        "/about - About RubyCoding\n"
        "/python - Learn Python\n"
        "/cpp - Learn C++\n"
        "/dsa - Learn DSA\n"
        "/motivate - Get motivation"
    )


# About Command
async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 SonuRuby\n\n"
        "Your Personal Coding Assistant!\n"
        "Learn Python, C++, DSA and programming concepts."
    )


# Python Command
async def python_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🐍 Python is a beginner-friendly programming language.\n"
        "It is used in AI, Web Development, Automation and Data Science."
    )


# C++ Command
async def cpp_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💻 C++ is a powerful programming language.\n"
        "It is widely used in DSA, competitive programming and software development."
    )


# DSA Command
async def dsa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 Learn DSA step by step!\n\n"
        "1. Arrays\n"
        "2. Strings\n"
        "3. Searching\n"
        "4. Sorting\n"
        "5. Linked List\n"
        "6. Stack and Queue\n"
        "7. Trees and Graphs"
    )


# Motivation Command
async def motivate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✨ Keep Learning, Keep Growing!\n\n"
        "Every expert was once a beginner.\n"
        "Never stop coding! 💻"
    )


# Main Function
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("python", python_info))
    app.add_handler(CommandHandler("cpp", cpp_info))
    app.add_handler(CommandHandler("dsa", dsa))
    app.add_handler(CommandHandler("motivate", motivate))

    print("SonuRuby Bot is running...")

    app.run_polling()



if __name__ == "__main__":
    main()