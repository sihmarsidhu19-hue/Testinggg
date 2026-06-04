import os
from github import Github
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# Telegram Bot Token
BOT_TOKEN = "8871407211:AAEjk1iifTplvZ8xHABaZ6NAnac6_h_b304"

# GitHub Settings
GITHUB_TOKEN = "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"
REPO_NAME = "sihmarsidhu19-hue/PAID"

github = Github(GITHUB_TOKEN)
repo = github.get_repo(REPO_NAME)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ZIP file bhejiye, main use GitHub repository me upload kar dunga."
    )


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    document = update.message.document

    if not document.file_name.endswith(".zip"):
        await update.message.reply_text(
            "Sirf ZIP files allowed hain."
        )
        return

    await update.message.reply_text("ZIP download ho rahi hai...")

    file = await context.bot.get_file(document.file_id)

    local_file = document.file_name
    await file.download_to_drive(local_file)

    try:
        with open(local_file, "rb") as f:
            content = f.read()

        github_path = f"uploads/{document.file_name}"

        repo.create_file(
            github_path,
            f"Upload {document.file_name}",
            content
        )

        await update.message.reply_text(
            f"Upload successful!\nFile: {document.file_name}"
        )

    except Exception as e:
        await update.message.reply_text(
            f"Error: {str(e)}"
        )

    finally:
        if os.path.exists(local_file):
            os.remove(local_file)


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.Document.ALL, handle_document)
    )

    print("Bot Started...")
    app.run_polling()


if __name__ == "__main__":
    main()