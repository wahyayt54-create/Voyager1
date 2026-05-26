from kivy.app import App
from kivy.uix.label import Label
import telebot, threading

bot = telebot.TeleBot("8614966626:AAFdp6q-PZoklWYgemppmXPxpG1LWHwMkjI")

class Voyager1App(App):
    def build(self):
        threading.Thread(target=bot.infinity_polling, daemon=True).start()
        return Label(text="Voyager1 System Online")

if __name__ == '__main__':
    Voyager1App().run()
