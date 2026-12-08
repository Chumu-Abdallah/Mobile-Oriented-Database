from kivy.lang import Builder
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.properties import StringProperty
from kivy.clock import Clock
from kivy.app import App
import os
from kivy.core.text import LabelBase
from kivy.properties import ListProperty
from kivy.uix.button import Button
from kivy.utils import get_color_from_hex
from screens.data_screen import (
    DataScreen,
    ResultsScreen,
    PaymentsScreen,
    ProfileScreen,
    CoursesScreen,
    ExamNumberScreen,
    IDScreen
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ICON_FONT = os.path.join(
    BASE_DIR,
    "assets",
    "MaterialIcons-Regular.ttf"
)

print("FONT PATH:", ICON_FONT)
print("FONT EXISTS:", os.path.exists(ICON_FONT))

LabelBase.register(
    name="MaterialIcons",
    fn_regular=ICON_FONT
)


KV_DASHBOARD = r"""
#:import dp kivy.metrics.dp
#:import get_color_from_hex kivy.utils.get_color_from_hex


<HomeCard>:
    markup: True
    background_normal: ""
    background_down: ""
    background_color: get_color_from_hex("#00000000")
    color: get_color_from_hex("#1E2A5A")
    font_size: "15sp"
    bold: True
    size_hint: 1, None
    height: dp(110)
    halign: "center"
    valign: "middle"
    text_size: self.size
    canvas.before:
        Color:
            rgba: self.card_color
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(12)]
    canvas.after:
        Color:
            rgba: get_color_from_hex("#D9D9D9")
        Line:
            width: dp(0.8)
            rounded_rectangle:[self.x, self.y, self.width, self.height, dp(12)]

<BottomNavButton@Button>:
    markup: True
    background_normal: ""
    background_color: get_color_from_hex("#FFFFFF")
    color: get_color_from_hex("#1E2A5A")
    font_size: "16sp"
    bold: True
    size_hint: 1, 1
    halign: "center"
    valign: "middle"
    text_size: self.size

    
# HOME / MAIN PAGE
<HomeContentScreen>:
    ScrollView:
        do_scroll_x: False
        BoxLayout:
            orientation: "vertical"
            padding: dp(8)
            spacing: dp(8)
            size_hint_y: None
            height: self.minimum_height
            canvas.before:
                Color:
                    rgba: get_color_from_hex("#E8E8E8")
                Rectangle:
                    pos: self.pos
                    size: self.size

            # deletgrid
            BoxLayout:
                orientation: "vertical"
                padding: dp(16)
                spacing: dp(12)
                size_hint_y: None
                height: self.minimum_height
                #canvas.before:
                    #Color:
                        #rgba: get_color_from_hex("#FFFFFF")
                    ##RoundedRectangle:
                        #pos: self.pos
                        #size: self.size
                        #radius: [dp(10)]

                # User guide        
                Label:
                    text: "Home"
                    font_size: "22sp"
                    bold: True
                    color: get_color_from_hex("#1E2A5A")
                    size_hint_y: None
                    height: self.texture_size[1] + dp(6)
                    halign: "left"
                    valign: "middle"
                    text_size: self.width, None

                # TYPING ANIMATION LABEL    
                Label:
                    id: typing_label
                    text: ""
                    markup: True
                    size_hint_y: None
                    height: self.texture_size[1] + dp(6)
                    color: get_color_from_hex("#1E2A5A")
                    font_size: "19sp"
                    text_size: self.width, None
                    halign: "left"
                    valign: "top"
                # END TYPING ANIMATION LABEL    

                # Button        
                GridLayout:
                    cols: 3
                    spacing: dp(10)
                    size_hint_y: None
                    height: dp(110)        

                    HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue7ef[/font][/size]\n[size=19]Module[/size]"
                        on_release: app.show_data("courses")

                    HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue2c0[/font][/size]\n[size=19]Exam\nNumber[/size]"
                        on_release: app.show_data("examination")

                    HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue873[/font][/size]\n[size=19]Timetable[/size]"
                        on_release: app.show_data("timetable")                 

                GridLayout:
                    cols: 3
                    spacing: dp(10)
                    size_hint_y: None
                    height: dp(110)

                    HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue80c[/font][/size]\n[size=19]Results[/size]"
                        on_release: app.show_data("results")

                    HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue9ba[/font][/size]\n[size=19]Post\nponements[/size]"
                        #on_release: app.show_data("postponements")

                    HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue897[/font][/size]\n[size=19]Change\nPassword[/size]"
                        on_release: app.root.get_screen("dashboard").ids.page_manager.current = "change_password"

                GridLayout:
                    cols: 3
                    spacing: dp(10)
                    size_hint_y: None
                    height: dp(110)
                
                    HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue80c[/font][/size]\n[size=19]E-leanging[/size]"
                        on_release: app.eleaning("https://elearning.iaa.ac.tz")
                
                        HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue9ba[/font][/size]\n[size=19]Isms-web[/size]"
                        on_release: app.oas("https://iaa.ac.tz/oas/S")
                
                        HomeCard:
                        text: "[size=50][font=MaterialIcons]\ue897[/font][/size]\n[size=19]OAS[/size]"
                        on_release: app.iaa_web("https://iaa.act.tz")
                                

                    
# CHANGE PASSWORD PAGE
<ChangePasswordScreen>:
    ScrollView:
        do_scroll_x: False
        do_scroll_y: True
        bar_width: dp(4)
        # Main page layout
        BoxLayout:
            orientation: "vertical"
            padding: dp(20)
            spacing: dp(12)
            # Page background
            canvas.before:
                Color:
                    rgba: get_color_from_hex("#E8E8E8")
                Rectangle:
                    pos: self.pos
                    size: self.size
            # Page heading
            Label:
                text: "Change Password"
                color: get_color_from_hex("#1E2A5A")
                font_size: "22sp"
                bold: True
                size_hint_y: None
                height: dp(45)

            # CURRENT PASSWORD
            RelativeLayout:
                size_hint_y: None
                height: dp(48)
                TextInput:
                    id: current_password
                    background_normal: ""
                    background_down: ""
                    hint_text: "Current Password"
                    password: True
                    multiline: False
                    size_hint_y: None
                    height: dp(50)
                    padding: dp(12), dp(14), dp(45), dp(14)
                    canvas.after:
                        Color:
                            rgba: get_color_from_hex("#000000")
                        Line:
                            rounded_rectangle: self.x, self.y, self.width, self.height, 8
                            width: 1.1

                # VIEW AND HIDE PASSWORD            
                Button:
                    id: toggle_password
                    text: "[font=MaterialIcons]\ue8f4[/font]"
                    markup: True
                    font_size: dp(24)
                    size_hint: None, None
                    size: dp(40), dp(40)
                    pos_hint: {"right": 0.99, "center_y": 0.5}
                    background_normal: ""
                    background_color: 0, 0, 0, 0
                    color: 0, 0, 0, 1
                    on_release:
                        current_password.password = not current_password.password
                        self.text = "[font=MaterialIcons]" + ("\ue8f5" if current_password.password else "\ue8f4") + "[/font]"

            # NEW PASSWORD
            RelativeLayout:
                size_hint_y: None
                height: dp(48)
                TextInput:
                    id: new_password
                    background_normal: ""
                    vbackground_down: ""
                    hint_text: "New Password"
                    password: True
                    multiline: False
                    size_hint_y: None
                    height: dp(50)
                    padding: dp(12), dp(14), dp(45), dp(14)
                    canvas.after:
                        Color:
                            rgba: get_color_from_hex("#000000")
                        Line:
                            rounded_rectangle: self.x, self.y, self.width, self.height, 8
                            width: 1.1

                # VIEW AND HIDE PASSWORD
                Button:
                    id: toggle_password
                    text: "[font=MaterialIcons]\ue8f4[/font]"
                    markup: True
                    font_size: dp(24)
                    size_hint: None, None
                    size: dp(40), dp(40)
                    pos_hint: {"right": 0.99, "center_y": 0.5}
                    background_normal: ""
                    background_color: 0, 0, 0, 0
                    color: 0, 0, 0, 1
                    on_release:
                        current_password.password = not current_password.password
                        self.text = "[font=MaterialIcons]" + ("\ue8f5" if current_password.password else "\ue8f4") + "[/font]"

            # CONFIRM NEW PASSWORD
            RelativeLayout:
                size_hint_y: None
                height: dp(48)
                TextInput:
                    id: confirm_password
                    background_normal: ""
                    background_down: ""
                    hint_text: "Confirm New Password"
                    password: True
                    multiline: False
                    size_hint_y: None
                    height: dp(50)
                    padding: dp(12), dp(14), dp(45), dp(14)

                    canvas.after:
                        Color:
                            rgba: get_color_from_hex("#000000")
                        Line:
                            rounded_rectangle: self.x, self.y, self.width, self.height, 8
                            width: 1.1

                # VIEW AND HIDE PASSWORD
                Button:
                    id: toggle_password
                    text: "[font=MaterialIcons]\ue8f4[/font]"
                    markup: True
                    font_size: dp(24)
                    size_hint: None, None
                    size: dp(40), dp(40)
                    pos_hint: {"right": 0.99, "center_y": 0.5}
                    background_normal: ""
                    background_color: 0, 0, 0, 0
                    color: 0, 0, 0, 1
                    on_release:
                        current_password.password = not current_password.password
                        self.text = "[font=MaterialIcons]" + ("\ue8f5" if current_password.password else "\ue8f4") + "[/font]"
            

            # CHANGE PASSWORD BUTTON
            Button:
                text: "Save"
                font_size: "24sp"
                background_normal: ""
                background_down: ""
                size_hint: None, None
                size: self.texture_size[0] + dp(40), dp(40)
                pos_hint: {"center_x": 0.5}
                height: dp(50)
                background_normal: ""
                background_color: get_color_from_hex("#008000")
                on_release: root.submit_password_change()
                canvas.after:
                    Color:
                        rgba: get_color_from_hex("#000000")
                    Line:
                        rounded_rectangle: self.x, self.y, self.width, self.height, 8
                        width: 1.1


<DashboardScreen>:
    name: "dashboard"
    BoxLayout:
        orientation: "vertical"

        # TOP HEADER
        BoxLayout:
            orientation: "vertical"
            size_hint_y: None
            height: dp(218)
            padding: dp(16), dp(12)
            spacing: dp(8)
            canvas.before:
                Color:
                    rgba: get_color_from_hex("#1E2A5A")
                Rectangle:
                    pos: self.pos
                    size: self.size

            BoxLayout:
                orientation: "horizontal"
                size_hint_y: None
                height: dp(52)
                spacing: dp(10)
                # Profile / Logo
                Image:
                    source: "logo.png"
                    size_hint_x: None
                    width: dp(48)

                BoxLayout:
                    orientation: "vertical"        
                    Label:
                        text: "Welcome,"
                        color: get_color_from_hex("#FFFFFF")
                        font_size: "16sp"
                        halign: "left"
                        valign: "bottom"
                        text_size: self.width, None

                    Label:
                        text: root.welcome
                        color: get_color_from_hex("#FFFFFF")
                        font_size: "16sp"
                        bold: True
                        halign: "left"
                        valign: "top"
                        text_size: self.width, None

                Label:
                    markup: True
                    text: "[size=40][font=MaterialIcons]\ue8b8[/font][/size]"
                    color: 1, 1, 1, 1
                    font_size: "22sp"
                    color: get_color_from_hex("#FFFFFF")
                    size_hint_x: None
                    width: dp(38)

            Widget:
                size_hint_y: None
                height: dp(1)
                canvas.before:
                    Color:
                        rgba: get_color_from_hex("#FFFFFF")
                    Rectangle:
                        pos: self.pos
                        size: self.size

            BoxLayout:
                orientation: "horizontal"
                size_hint_y: None
                height: dp(30)
                Label:
                    text: root.academic_year
                    color: get_color_from_hex("#FFFFFF")
                    font_size: "18sp"
                    halign: "left"
                    text_size: self.width, None

                Label:
                    text: root.semester
                    color: get_color_from_hex("#FFFFFF")
                    font_size: "18sp"
                    halign: "right"
                    text_size: self.width, None

            # ID CARD        
            BoxLayout:
                orientation: "vertical"
                size_hint_y: None
                height: dp(72)
                padding: dp(14), dp(8)
                spacing: dp(2)
                canvas.before:
                    Color:
                        rgba: get_color_from_hex("#FFFFFF")
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [dp(8)]
                # Reg_no + Nta 7
                FloatLayout:
                    #orientation: "horizontal"
                    size_hint_y: None
                    height: dp(30)     
                    Label:
                        text: root.reg_no
                        color: get_color_from_hex("#1E2A5A")
                        font_size: "19sp"
                        bold: True
                        halign: "left"
                        valign: "middle"
                        text_size: self.width, None
                        size_hint_y: None
                        height: dp(30)
                        pos_hint: {"x": 0, "center_y": 0.5}

                    BoxLayout:
                        orientation: "horizontal"
                        size_hint: None, None
                        size: dp(82), dp(24)
                        #width: dp(95)
                        #padding: dp(12)
                        spacing: dp(3)
                        pos_hint: {"right": 1, "center_y": 0.5}    
                        Label:
                            text: "Nta 7"
                            color: get_color_from_hex("#1E2A5A")
                            #markup: True
                            font_size: "19sp"
                            bold: True                  
                            halign: "right"
                            valign: "middle"
                            text_size: self.width, None
                            size_hint_x: None
                            width: dp(52)
                        Label:
                            text: "2"
                            color: get_color_from_hex("#FFFFFF")
                            font_size: "15sp"
                            bold: True
                            halign: "center"
                            valign: "middle"
                            text_size: self.size
                            size_hint_x: None
                            width: dp(22)
                            canvas.before:
                                Color:
                                    rgba: get_color_from_hex("#FF0000")
                                RoundedRectangle:
                                    pos: self.pos
                                    size: self.size
                                    radius: [dp(4)]                                               

                Label:
                    text: root.programme_name
                    color: get_color_from_hex("#1E2A5A")
                    font_size: "17sp"
                    bold: True
                    halign: "left"
                    valign: "middle"
                    text_size: self.width, None

        # INNER PAGE MANAGER
        ScreenManager:
            id: page_manager
            size_hint: 1, 1

        # BOTTOM NAVIGATION
        BoxLayout:
            orientation: "horizontal"
            size_hint_y: None
            height: dp(64)

            canvas.before:
                Color:
                    rgba: get_color_from_hex("#FFFFFF")
                Rectangle:
                    pos: self.pos
                    size: self.size

            BottomNavButton:
                text: "[size=40][font=MaterialIcons]\ue88a[/font][/size]\n[size=17]Home[/size]"
                markup: True
                background_color: get_color_from_hex("#E6F0FF")
                on_release: app.show_home()

            BottomNavButton:
                text: "[size=40][font=MaterialIcons]\ue870[/font][/size]\n[size=17]Payments[/size]"
                markup: True
                on_release: app.show_data("payments")

            BottomNavButton:
                text: "[size=40][font=MaterialIcons]\ue853[/font][/size]\n[size=17]Profile[/size]"
                markup: True
                on_release: app.show_data("profile")

            BottomNavButton:
                text: "[size=40][font=MaterialIcons]\ue8ac[/font][/size]\n[size=17]Logout[/size]"
                color: get_color_from_hex("#FF0000")
                background_color: get_color_from_hex("#FFFFFF")
                background_normal: ""
                background_down: ""
                markup: True
                # Active on press
                on_press:
                    self.background_color: get_color_from_hex("#FF0000")
                    self.color = get_color_from_hex("#FFFFFF")
                # Active on release
                on_release:
                    self.background_color: get_color_from_hex("#FFFFFF")
                    self.color = get_color_from_hex("#FF0000")
                    app.logout()
"""
class HomeCard(Button):
    card_color = ListProperty(get_color_from_hex("#FFFFFF"))
# CHANGE PASSWORD SCREEN
class ChangePasswordScreen(Screen):

    # Store the message displayed to the student
    status = StringProperty("")
    # Default status message color
    status_color = ListProperty(
        get_color_from_hex("#1E2A5A")
    )

    # SUBMIT PASSWORD CHANGE
    def submit_password_change(self):
        # Get the running application
        app = App.get_running_app()
        current = self.ids.current_password.text
        new = self.ids.new_password.text
        confirm = self.ids.confirm_password.text

        # Call the main application password function
        success, message = app.change_password(
            current,
            new,
            confirm
        )
    
        if message is None:
            message = "password changed successfully." if success else "Password not match."

        self.status = message    
            
        if success:
            App.get_running_app().show_notice("password changed successfully.", success=True) 
            self.clear_password_fields()
        else:
            App.get_running_app().show_notice("Password not match.", success=False)

    # CLEAR PASSWORD INPUT FIELDS
    def clear_password_fields(self):
        self.ids.current_password.text = ""
        self.ids.new_password.text = ""
        self.ids.confirm_password.text = ""    

# HOME SCREEN TYPING ANIMATION
class HomeContentScreen(Screen):
    def start_typing(self, dt=None):
        # Cancel previous typing event
        if hasattr(self, "typing_event") and self.typing_event:
            self.typing_event.cancel()
        self.full_text = (
            "Welcome to IAA! Access your profile, modules, coursework, timetable, "
            "results, and payment information through this platform."
        )
        self.current_text = ""
        self.index = 0
        # Clear text before animation starts
        self.ids.typing_label.text = ""
        # Start typing letter by letter
        self.typing_event = Clock.schedule_interval(
            self.update_typing, 0.05
        )
    def update_typing(self, dt):
        if self.index < len(self.full_text):
            self.current_text += self.full_text[self.index]
            self.ids.typing_label.text = self.current_text
            self.index += 1
            return True
        self.typing_event = None
        return False
# END OF TYPING ANIMATION

Builder.load_string(KV_DASHBOARD)

class DashboardScreen(Screen):

    welcome = StringProperty("")
    reg_no = StringProperty("")
    programme_name = StringProperty("")
    academic_year = StringProperty("")
    semester = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        page_manager = self.ids.page_manager

        # HOME PAGE
        page_manager.add_widget(
            HomeContentScreen(name="home")
        )

        # COURSES PAGE
        page_manager.add_widget(
            CoursesScreen(name="courses")
        )

        # EXAM NUMBER PAGE
        page_manager.add_widget(
            ExamNumberScreen(name="examination")
        )

        # STUDENT ID PAGE
        page_manager.add_widget(
            IDScreen(name="id")
        )

        # RESULTS PAGE
        page_manager.add_widget(
            ResultsScreen(name="results")
        )

        # COURSEWORK PAGE
        page_manager.add_widget(
            DataScreen(name="coursework")
        )

        # EXAMINATION RESULTS PAGE
        page_manager.add_widget(
            DataScreen(name="examination_results")
        )


        # STUDENT TIMETABLE PAGE
        page_manager.add_widget(
            DataScreen(name="timetable")
        )

        # PAYMENTS PAGE
        page_manager.add_widget(
            PaymentsScreen(name="payments")
        )

        # PROFILE PAGE
        page_manager.add_widget(
            ProfileScreen(name="profile")
        )

    
        # CHANGE PASSWORD PAGE
        page_manager.add_widget(
            ChangePasswordScreen(name="change_password")
        )

        page_manager.current = "home"
