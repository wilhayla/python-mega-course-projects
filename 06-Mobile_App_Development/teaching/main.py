from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from hoverable import HoverBehavior
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
import json, glob
import os
from datetime import datetime
import random

Builder.load_file('design.kv')

class LoginScreen(Screen):
    def sign_up(self):
        self.manager.current = "sign_up_screen"
    
    def login(self, uname, pword):
        base_path = os.path.dirname(__file__)
        file_path = os.path.join(base_path, "users.json")

        try:
            with open(file_path) as file:
                users = json.load(file)
            if uname in users and users[uname]['password'] == pword:
                self.manager.current = "login_screen_success"
            else:
                self.ids.login_wrong.text = "Wrong username or password"

        except (FileNotFoundError, json.decoder.JSONDecodeError):
            print("No se encuentra la base de datos de usuarios")

class RootWidget(ScreenManager):
    pass

class SignUpScreen(Screen):
    def add_user(self, uname, pword):
        base_path = os.path.dirname(__file__)
        file_path = os.path.join(base_path, "users.json")

        try:
            with open(file_path, "r") as file:
                users = json.load(file)
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            users = {}
        
        users[uname] = {
            'username':uname, 
            'password': pword,
            'created': datetime.now().strftime("%Y-%m-%d %H-%M-%S")
            }

        with open(file_path, "w") as file:
            json.dump(users, file, indent=4)
        
        self.manager.current = "sign_up_screen_success"

        print(f"¡Exito! Archivo actualizado en: {file_path}")

class SignUpScreenSuccess(Screen):

    def go_to_login(self):
        self.manager.transition.direction = 'right'
        self.manager.current = "login_screen"
        
class LoginScreenSuccess(Screen):
    def log_out(self):
        self.manager.transition.direction = 'right'
        self.manager.current = "login_screen"

    def get_quote(self, feel):
        feel = feel.lower()

        base_path = os.path.dirname(__file__)
        search_path = os.path.join(base_path, "quotes", "*.txt")

        available_feelings_paths = glob.glob(search_path)
        available_feelings = [os.path.basename(f).replace(".txt", "") for f in available_feelings_paths]
        
        print(f"Archivos encontrados: {available_feelings}")

        if feel in available_feelings:
            with open(os.path.join(base_path, "quotes", f"{feel}.txt"), encoding="utf-8") as file:
                quotes = file.readlines()
            self.ids.quote.text = random.choice(quotes)
        else:
            self.ids.quote.text = "Try another feeling"

class ImageButton(ButtonBehavior, HoverBehavior, Image ):
    pass


class MainApp(App):
    def build(self):
        return RootWidget()
    
if __name__ == "__main__":
    MainApp().run()