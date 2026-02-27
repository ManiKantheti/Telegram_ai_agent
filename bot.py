# bot.py

import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

from agent import plan_task
from tools.gmail_api_tool import send_email_gmail_api
from tools.system_tool import open_application
from tools.file_tool import open_file, read_file, list_files
from tools.ddg_search_tool import ddg_search
from tools.product_analyzer_tool import analyze_products

load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")


# ✅ Telegram has 4096 character limit
async def send_long_message(update: Update, text: str, chunk_size: int = 4000):
    text = str(text)

    for i in range(0, len(text), chunk_size):
        await update.message.reply_text(text[i:i + chunk_size])


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_input = update.message.text

    try:
        plan = plan_task(user_input)

        tool = plan.get("tool")
        args = plan.get("arguments", {})

        # ===============================
        # 📧 SEND EMAIL
        # ===============================
        if tool == "send_email":
            await update.message.reply_text(
                "🔐 If this is your first time, browser will open for Gmail login."
            )

            result = send_email_gmail_api(
                args.get("to"),
                args.get("subject"),
                args.get("body")
            )

        # ===============================
        # 💻 OPEN APPLICATION
        # ===============================
        elif tool == "open_application":
            result = open_application(args.get("app_name"))

        # ===============================
        # 🔎 SEARCH PRODUCTS
        # ===============================
        elif tool == "search_product":
            query = args.get("query")

            if not query:
                result = "❌ No search query provided."
            else:
                await update.message.reply_text("🔎 Searching products...")

                products = ddg_search(query)

                if not products:
                    result = "❌ No products found from search."
                else:
                    result = analyze_products(products)

        # ===============================
        # 📂 OPEN FILE
        # ===============================
        elif tool == "open_file":
            result = open_file(args.get("file_path"))

        # ===============================
        # 📖 READ FILE
        # ===============================
        elif tool == "read_file":
            result = read_file(args.get("file_path"))

        # ===============================
        # 📁 LIST FILES
        # ===============================
        elif tool == "list_files":
            result = list_files(args.get("path", "."))

        else:
            result = "⚠ Unsupported request."

    except Exception as e:
        result = f"❌ Error: {str(e)}"

    # ✅ Always use safe message sender
    await send_long_message(update, result)


def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🚀 AI OS Agent Running...")
    app.run_polling()


if __name__ == "__main__":
    main()