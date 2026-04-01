import requests
import telebot
from typing import Final
from dotenv import load_dotenv
from moviepy.editor import *
from PIL import Image
import numpy as np
import os


load_dotenv()

TOKEN: Final = os.getenv("TOKEN")
LINK: Final = "t.me/nnonymous_bot"

# creates the bot instance
bot = telebot.TeleBot(TOKEN)

# Dictionary to keep track of users who have issued the /reduce command
user_reduce_state = {}


def download_video(message):
    # Get the file ID
    file_id = message.video.file_id

    # Get the file information
    file_info = bot.get_file(file_id)

    # Get the file path
    file_path = file_info.file_path

    # Construct the file URL
    file_url = f'https://api.telegram.org/file/bot{TOKEN}/{file_path}'

    # Download the video
    video_data = requests.get(file_url).content

    # Save the video locally
    download_video_path = 'received_video.mp4'
    with open(download_video_path, 'wb') as video_file:
        video_file.write(video_data)

    bot.reply_to(message, "Loaded the video successfully")

    return download_video_path


def compress_video(download_video_path):
    # Define a custom resize function using PIL with LANCZOS filter
    def custom_resize(clip, new_size_factor):
        def resize_frame(frame):
            pil_img = Image.fromarray(frame)
            new_size = (int(pil_img.width * new_size_factor), int(pil_img.height * new_size_factor))
            resized_img = pil_img.resize(new_size, Image.LANCZOS)
            return np.array(resized_img)

        return clip.fl_image(resize_frame)

    clip = VideoFileClip(download_video_path)

    # Get original width and height
    original_width = clip.w
    original_height = clip.h
    print(f"Original video dimensions: {original_width} x {original_height}")

    # Resize the video to downsize by 50%
    resized_clip = custom_resize(clip, 0.5)

    # Get resized dimensions
    resized_width = resized_clip.w
    resized_height = resized_clip.h
    print(f"Resized video dimensions: {resized_width} x {resized_height}")

    # Define output path for resized video
    reduced_video_path = os.path.splitext(download_video_path)[0] + "_resized.mp4"

    # Save the resized video
    resized_clip.write_videofile(reduced_video_path, codec='libx264', audio_codec='aac')

    return reduced_video_path


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, '''Welcome to Annonymous Video Reducer Bot!
                            I can help you reduce the size of your videos.
                            Try beginning with /reduce''')


@bot.message_handler(commands=['reduce'])
def reduce_command(message):
    user_reduce_state[message.chat.id] = True
    bot.reply_to(message, "Please send the video to be reduced")


@bot.message_handler(content_types=['video'])
def handle_video(message):
    if user_reduce_state.get(message.chat.id):
        try:
            bot.reply_to(message, "Received the video")
            bot.reply_to(message, "Hangout while I process the video...")

            download_video_path = download_video(message)

            bot.reply_to(message, "Compressing size...")

            resized_video_path = compress_video(download_video_path)

            user_reduce_state[message.chat.id] = False

        except Exception as e:
            bot.reply_to(message, f"An error occurred: {e}")

        else:
            with open(resized_video_path, 'rb') as video_file:
                bot.send_video(message.chat.id, video_file)
            bot.reply_to(message, "Enjoy!")

    else:
        bot.reply_to(message, "Please send the /reduce command first.")


@bot.message_handler(func=lambda msg: True)
def echo_all(message):
    bot.reply_to(message, "I am only limited to the listed / commands")


print("The bot is live")
bot.infinity_polling()
