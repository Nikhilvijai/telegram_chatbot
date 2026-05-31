import logging
from aiogram import Bot,Dispatcher,executor,types
from dotenv import load_dotenv
import os
import openai
import sys


load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")
TELEGRAM_BOT = os.getenv("TELEGRAM_BOT")

class Reference:
    def __init__(self) -> None:
        self.response = ""


reference = Reference()
model_name = "gpt-3.5-turbo"

bot = Bot(token=TELEGRAM_BOT)
dispatcher = Dispatcher(bot)

@dispatcher.message_handler(commands=['start'])
async def command_start_handler(message: types.Message):
    await message.reply("Hi!\nI am heyybot\nPowered by aiogram.\nPlease enter /help for instructions.")

@dispatcher.message_handler(commands=['help'])
async def command_help_handler(message: types.Message):
    help_command = """
        Hi there ,im telegram bot created by nikhil vijai, please follow these commands-
        /start - to start the conversation
        /clear - to clear the past conversation and context
        /help - to get this help menu
        i hope this helps. :)
        """
    await message.reply(help_command)


def clear_past():
    reference.response = ""

@dispatcher.message_handler(commands=['clear'])
async def clear(message: types.Message):
    clear_past()
    await message.reply("cleared the entire conversation")


@dispatcher.message_handler()
async def chatgpt(message: types.Message):
    print(f">>> USER: \n\t{message.text}")
    response = openai.chat.completions.create(
        model = model_name,
        messages=[
            {"role":"assistant","content":reference.response},
            {"role":"user","content":message.text}
        ]
    )
    reference.response = response.choices[0].message.content
    print(f">>> chatGpt: \n\t{reference.response}")
    await bot.send_message(chat_id = message.chat.id, text = reference.response)

if __name__ == "__main__":
    executor.start_polling(dispatcher,skip_updates=True)
