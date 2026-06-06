from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes


API_KEY ="8813568264:AAHqt8U4FhZIK8jHPE9XsHqOJJp0o-2GwVU"

tasks = []

# start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Hello! I am your To-Do List Bot. Use /add to add tasks, /list to see your tasks, and /remove to delete tasks.')

# add command
async def add(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    task = ' '.join(context.args)
    if task:
        tasks.append(task)
        await update.message.reply_text(f'Task "{task}" added to your to-do list.')
    else:
        await update.message.reply_text('Please provide a task to add. Usage: /add <task>')

# list command
async def list_tasks(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if tasks:
        task_list = '\n'.join(f"{idx + 1}. {task}" for idx, task in enumerate(tasks))
        await update.message.reply_text(f'Your To-Do List:\n{task_list}')
    else:
        await update.message.reply_text('Your to-do list is empty.')

# remove command
async def remove(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        task_number = int(context.args[0]) - 1
        if 0 <= task_number < len(tasks):
            removed_task = tasks.pop(task_number)
            await update.message.reply_text(f'Task "{removed_task}" removed from your to-do list.')
        else:
            await update.message.reply_text('Invalid task number. Please provide a valid number from the list.')
    except (IndexError, ValueError):
        await update.message.reply_text('Please provide a valid task number to remove. Usage: /remove <task_number>')

        # main function to run the bot
def main() -> None:
    app = ApplicationBuilder().token(API_KEY).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(CommandHandler("list", list_tasks))
    app.add_handler(CommandHandler("remove", remove))

    print("Bot is running...")

    app.run_polling()

if __name__ == '__main__':
    main()