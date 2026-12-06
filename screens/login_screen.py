from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty
from kivy.clock import Clock
from kivy.graphics import Rotate
from kivy.graphics.context_instructions import PushMatrix, PopMatrix
from kivy.animation import Animation
from kivy.uix.floatlayout import FloatLayout
from kivy.properties import StringProperty, NumericProperty, ListProperty

KV_LOGIN = r"""
#:import dp kivy.metrics.dp
#:import get_color_from_hex kivy.utils.get_color_from_hex

<OrbitLayout>:
    canvas.before:
        PushMatrix
        Rotate:
            angle: self.angle
            origin: self.center
    canvas.after:
        PopMatrix

# SPLASH SCREEN DESIGN
<SplashScreen>:
    FloatLayout:
        # Splash screen background
        canvas.before:
            Color:
                rgba: get_color_from_hex("#00537A")
            Rectangle:
                pos: self.pos
                size: self.size
        # Application logo
        Image:
            id: splash_logo
            source: "logo.png"
            size_hint: 0.45, 0.45
            pos_hint: {"center_x": 0.5, "center_y": 0.6}
        # Application name
        Label:
            text: "STUDENT-APP"
            font_size: "28sp"
            bold: True
            color: 1, 1, 1, 1
            size_hint: None, None
            size: self.texture_size
            pos_hint: {"center_x": 0.5, "center_y": 0.35}
        # Rotating loading text around the logo
        OrbitLayout:
            id: loading_orbit
            size_hint: None, None
            size: dp(220), dp(220)
            pos_hint: {"center_x": 0.5, "center_y": 0.6}
            Label:
                id: loading_text
                text: "Loading..."
                font_size: "24sp"
                bold: True
                color: 0, 0.4, 1, 1
                size_hint: None, None
                size: self.texture_size
                pos_hint: {"center_x": 0.50, "center_y": -0.35}
                pos: (self.parent.width - self.width) / 2, self.parent.height - self.height

# LOGIN SCREEN
<LoginScreen>:
    name: "login"
    FloatLayout:
        canvas.before:
            Color:
                rgba: get_color_from_hex("#00537A")
            Rectangle:
                pos: self.pos
                size: self.size
            # Login box in login page
        BoxLayout:
            id: login_card
            orientation: "vertical"
            padding: dp(24)
            spacing: dp(12)
            size_hint: 0.88, 0.62
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            opacity: 0
            canvas.before:
                Color:
                    rgba: get_color_from_hex("#FFFFFF")
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [dp(6)]
            Widget:
                size_hint_y: .18
            Label:
                id: title_label
                text: "[b]STUDENT-APP[/b]"
                markup: True
                font_size: "27sp"
                color: get_color_from_hex("#00537A")
                size_hint_y: None
                height: dp(55)
                opacity: 0
            # Registretion number input for login
            Label:
                text: "Sign in using your registration number"
                color: get_color_from_hex("#404040")
                size_hint_y: None
                height: dp(30)
            RelativeLayout:
                size_hint_y: None
                height: dp(48)    
                TextInput:
                    id: regno
                    hint_text: "RegistrationNo."
                    halign: "center"
                    multiline: False
                    size_hint_y: None
                    height: dp(48)
                    background_normal: ""
                    background_active: ""
                    background_color: get_color_from_hex("#FFFFFF")
                    foreground_color: get_color_from_hex("#000000")
                    cursor_color: get_color_from_hex("#00537A")
                    font_size: "15sp"
                    canvas.after:
                        Color:
                            rgba: get_color_from_hex("#000000")
                        Line:
                            rounded_rectangle: self.x, self.y, self.width, self.height, 8
                            width: 1.1
                Label:
                    markup: True
                    text: "[size=25][font=MaterialIcons]\ue853[/font][/size]"
                    pos_hint: {"left": 0.99, "center_y": 0.5}
                    size_hint: None, None
                    color: 0, 0, 0, 1            
            # Input password for login                        
            #image: 
                #source: "lock.png"       
            RelativeLayout:
                size_hint_y: None
                height: dp(48)

                TextInput:
                    id: password
                    hint_text: "Password"
                    halign: "center"
                    password: True
                    multiline: False
                    size_hint: 1, 1
                    pos_hint: {"x": 0, "y": 0}
                    padding: dp(10), dp(14), dp(45), dp(14)
                    background_normal: ""
                    background_active: ""
                    background_color: get_color_from_hex("#FFFFFF")
                    foreground_color: get_color_from_hex("#000000")
                    cursor_color: get_color_from_hex("#00537A")
                    font_size: "15sp"

                    canvas.after:
                        Color:
                            rgba: get_color_from_hex("#000000")
                        Line:
                            rounded_rectangle: self.x, self.y, self.width, self.height, 8
                            width: 1.1

                Button:
                    id: toggle_password
                    text: "[size=25][font=MaterialIcons]\ue8f4[/font]"
                    markup: True
                    font_size: dp(24)
                    size_hint: None, None
                    size: dp(40), dp(40)
                    pos_hint: {"right": 0.99, "center_y": 0.5}
                    background_normal: ""
                    background_color: 0, 0, 0, 0
                    color: 0, 0, 0, 1
                    on_release:
                        password.password = not password.password
                        self.text = "[size=25][font=MaterialIcons]" + ("\ue8f5" if password.password else "\ue8f4") + "[/font]"
                Label:
                    markup: True
                    text: "[size=25][font=MaterialIcons]\ue897[/font][/size]"
                    pos_hint: {"left": 0.99, "center_y": 0.5}
                    size_hint: None, None
                    color: 0, 0, 0, 1
                               
            Button:
                id: login_btn
                text: "LOGIN"
                size_hint_y: None
                height: dp(48)
                background_normal: ""
                background_down: ""
                background_disabled_normal: ""
                background_color: 0, 0, 0, 0
                border: 0, 0, 0, 0
                color: get_color_from_hex("#FFFFFF")
                font_size: "15sp"
                bold: True
                on_release: root.login(regno.text, password.text)
                canvas.before:
                    Color:
                        rgba: root.animated_color
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [8]
                    Color:
                        rgba: get_color_from_hex("#000000")
                    Line:
                        rounded_rectangle: self.x, self.y, self.width, self.height, 8
                        width: 1.1
                                               
                # Output message When login failed    
            Label:
                id: message
                text: root.message
                color: get_color_from_hex("#A50000")
                size_hint_y: None
                height: dp(38)
               # Demo Registretion number and Password    
            Label:
                text: "Reg No: IA/BCS/2026/001  |  Password: student123"
                font_size: "12sp"
                color: get_color_from_hex("#595959")
                size_hint_y: None
                height: dp(30)
            Widget:
                size_hint_y: .18
"""
# ROTATING LOADING TEXT
class OrbitLayout(FloatLayout):
    angle = NumericProperty(0)

Builder.load_string(KV_LOGIN)


# SPLASH SCREEN
class SplashScreen(Screen):
    def on_enter(self, *args):
        # 1. Logo pulse animation
        logo = self.ids.splash_logo
        pulse = (
            Animation(
                opacity=0.4,
                size_hint=(0.40, 0.40),
                duration=0.8,
                t="in_out_sine"
            ) +
            Animation(
                opacity=1,
                size_hint=(0.45, 0.45),
                duration=0.8,
                t="in_out_sine"
            )
        )
        pulse.repeat = True
        pulse.start(logo)
        # 2. Rotate loading text around logo
        orbit = self.ids.loading_orbit
        rotation = Animation(
            angle=360,
            duration=0.9,
            t="linear"
        )
        rotation.repeat = True
        rotation.start(orbit)
        # 3. Change loading text color: Blue to Yellow
        loading = self.ids.loading_text
        color_animation = (
            Animation(
                color=(0, 0.4, 1, 1),
                duration=1.0
            ) +
            Animation(
                color=(1, 0.85, 0, 1),
                duration=1.0
            )
        )
        color_animation.repeat = True
        color_animation.start(loading)
        # 4. Move to login after 2.5 seconds
        Clock.schedule_once(self.go_to_login, 2.5)
    def go_to_login(self, dt):
        Animation.cancel_all(self.ids.splash_logo)
        Animation.cancel_all(self.ids.loading_orbit)
        Animation.cancel_all(self.ids.loading_text)
        self.manager.current = "login"


# LOGIN SCREEN
class LoginScreen(Screen):
    message = StringProperty("")
    animated_color = ListProperty([0.65, 0, 0, 1])
    def on_enter(self, *args):
        Animation.cancel_all(self.ids.login_card)
        Animation.cancel_all(self.ids.title_label)
        Animation.cancel_all(self.ids.login_btn)
        card = self.ids.login_card
        title = self.ids.title_label
        card.opacity = 0
        card.pos_hint = {
            "center_x": 0.5,
            "center_y": 0.40
        }
        card_anim = Animation(
            opacity=1,
            pos_hint={
                "center_x": 0.5,
                "center_y": 0.5
            },
            duration=1.4,
            t="out_back"
        )
        card_anim.start(card)
        title.opacity = 0
        Clock.schedule_once(
            lambda dt: self.start_title_animation(),
            0.5
        )
        Clock.schedule_once(
            lambda dt: self.start_button_animation(),
            1.0
        )
        self.ids.regno.opacity = 0
        self.ids.password.opacity = 0

        Clock.schedule_once(
            lambda dt: Animation(opacity=1, duration=1.2).start(self.ids.regno),
            0.5
        )
        Clock.schedule_once(
            lambda dt: Animation(opacity=1, duration=1.2).start(self.ids.password),
            0.7
        )
    def start_title_animation(self):
        title = self.ids.title_label
        anim = (
            Animation(opacity=0.1, duration=1.3) +
            Animation(opacity=1, duration=1.3)
        )
        anim.repeat = True
        anim.start(title)
    def start_button_animation(self):
        btn = self.ids.login_btn
    def start_button_animation(self):
        glow = (
             Animation(
                animated_color=(1, 0.15, 0.15, 1),
                duration=1.5
            ) +
            Animation(
                animated_color=(0.65, 0, 0, 1),
                duration=1.2
            )
        )

        glow.repeat = True
        glow.start(self)        


    # STOP ANIMATIONS
    def on_leave(self, *args):
        Animation.cancel_all(self.ids.login_card)
        Animation.cancel_all(self.ids.title_label)
        Animation.cancel_all(self.ids.login_btn)
        Animation.cancel_all(self.ids.regno)
        Animation.cancel_all(self.ids.password)
    def login(self, regno, password):
        btn = self.ids.login_btn 
        Animation(opacity=0.7, duration=0.08) + Animation(opacity=1, duration=0.08)
        Animation(opacity=0.7, duration=0.08).start(btn)
        student = App.get_running_app().db.authenticate(regno.strip(), password)
        if student:
            app = App.get_running_app()
            app.current_student = student
            self.message = ""
            # remove reg no and password from screen  after login
            self.ids.regno.text = ""
            self.ids.password.text = ""
            # dashboard page if login is ok
            dashboard = app.root.get_screen("dashboard")
            # Data from database - every one see his/har data
            dashboard.welcome = student["full_name"]
            dashboard.reg_no = student["reg_no"]
            dashboard.programme_name = student["programme"]
            dashboard.academic_year = student["academic_year"]
            dashboard.semester = student["semester"]
            app.show_home()
            Clock.schedule_once(lambda dt: setattr(app.root, 'current', "dashboard"), 0.25)
        else:
            # messages when invalid Registration number or incorrect password
            App.get_running_app().show_notice("Invalid registration number or password.")
            # remove registratin number  and Password after login failed 
            self.ids.regno.text = ""
            self.ids.password.text = ""
            # Animation when login failed
            card = self.ids.login_card
            shake = Animation(pos_hint={'center_x': 0.48, 'center_y': 0.5}, duration=0.06) + \
                    Animation(pos_hint={'center_x': 0.52, 'center_y': 0.5}, duration=0.06) + \
                    Animation(pos_hint={'center_x': 0.49, 'center_y': 0.5}, duration=0.06) + \
                    Animation(pos_hint={'center_x': 0.51, 'center_y': 0.5}, duration=0.06) + \
                    Animation(pos_hint={'center_x': 0.5, 'center_y': 0.5}, duration=0.06)
            shake.start(card)