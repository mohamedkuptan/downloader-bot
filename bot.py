import telebot
import yt_dlp
import os

# Your Active Token
TOKEN = "8764880300:AAGhhuoZxHA7UPF1Qo1IqnrXne3JQUD5Gw0"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome Mohamed! Send me a video link (YouTube, TikTok, FB) to download it.")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text
    if not url.startswith('http'):
        bot.reply_to(message, "Please send a valid link.")
        return

    bot.reply_to(message, "Downloading... Please wait.")
    
    try:
        ydl_opts = {
            'format': 'best',
            'outtmpl': 'video.mp4',
            'quiet': True
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        with open('video.mp4', 'rb') as video:
            bot.send_video(message.chat.id, video)
        
        os.remove('video.mp4')
        
    except Exception as e:
        bot.reply_to(message, "Error downloading the video. Try another link.")

print("--- Video Downloader is LIVE ---")
bot.polling()
