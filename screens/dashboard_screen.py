from kivy.lang import Builder
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.properties import StringProperty

import os

from kivy.core.text import LabelBase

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


<HomeCard@Button>:
    markup: True
    background_normal: ""
    background_color: get_color_from_hex("#FFFFFF")
    color: get_color_from_hex("#1E2A5A")
    font_size: "15sp"
    bold: True
    size_hint: 1, None
    height: dp(110)
    halign: "center"
    valign: "middle"
    text_size: self.size


<BottomNavButton@Button>:
    markup: True
    background_normal: ""
    background_color: get_color_from_hex("#FFFFFF")
    color: get_color_from_hex("#1E2A5A")
    font_size: "13sp"
    bold: True
    size_hint: 1, 1
    halign: "center"
    valign: "middle"
    text_size: self.size


<HomeContentScreen>:

    ScrollView:
        do_scroll_x: False

        BoxLayout:
            orientation: "vertical"
            padding: dp(12)
            spacing: dp(12)
            size_hint_y: None
            height: self.minimum_height

            canvas.before:
                Color:
                    rgba: get_color_from_hex("#A8A8A8")
                Rectangle:
                    pos: self.pos
                    size: self.size

            GridLayout:
                cols: 3
                spacing: dp(10)
                size_hint_y: None
                height: dp(110)

                HomeCard:
                    text: "[size=40][font=MaterialIcons][/font][/size]\n[size=15]Courses[/size]"
                    on_release: app.show_data("courses")

                HomeCard:
                    text: "[size=40][font=MaterialIcons][/font][/size]\n[size=15]Exam Number[/size]"
                    on_release: app.show_data("examination")

                HomeCard:
                    text: "[size=40][font=MaterialIcons][/font][/size]\n[size=15]ID[/size]"
                    on_release: app.show_data("id")

            GridLayout:
                cols: 3
                spacing: dp(10)
                size_hint_y: None
                height: dp(110)

                HomeCard:
                    text: "[size=40][font=MaterialIcons][/font][/size]\n[size=15]Results[/size]"
                    on_release: app.show_data("results")

            BoxLayout:
                orientation: "vertical"
                padding: dp(16)
                spacing: dp(10)
                size_hint_y: None
                height: dp(340)

                canvas.before:
                    Color:
                        rgba: get_color_from_hex("#FFFFFF")
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [dp(10)]

                Label:
                    text: "Welcome to Student Management System"
                    font_size: "19sp"
                    bold: True
                    color: get_color_from_hex("#1E2A5A")
                    size_hint_y: None
                    height: dp(45)
                    halign: "left"
                    text_size: self.width, None

                Label:
                    text: "Access your academic information using the navigation menu.\\n\\nYou can view your profile, courses, coursework, examination details, results and payment information."
                    markup: True
                    color: get_color_from_hex("#1E2A5A")
                    font_size: "15sp"
                    text_size: self.width, None
                    halign: "left"
                    valign: "top"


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

                Label:
                    text: "◉"
                    font_size: "34sp"
                    color: get_color_from_hex("#FFFFFF")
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
                    text: "⚙"
                    font_size: "28sp"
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

            BoxLayout:
                orientation: "vertical"
                size_hint_y: None
                height: dp(82)
                padding: dp(14), dp(10)
                spacing: dp(4)

                canvas.before:
                    Color:
                        rgba: get_color_from_hex("#FFFFFF")
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [dp(8)]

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
                text: "[size=30][font=MaterialIcons][/font][/size]\n[size=13]Home[/size]"
                markup: True
                background_color: get_color_from_hex("#E6F0FF")
                on_release: app.show_home()

            BottomNavButton:
                text: "[size=30][font=MaterialIcons][/font][/size]\n[size=13]Payments[/size]"
                markup: True
                on_release: app.show_data("payments")

            BottomNavButton:
                text: "[size=30][font=MaterialIcons][/font][/size]\n[size=13]Profile[/size]"
                markup: True
                on_release: app.show_data("profile")

            BottomNavButton:
                text: "[size=30][font=MaterialIcons][/font][/size]\n[size=13]Logout[/size]"
                markup: True
                on_release: app.logout()
"""


class HomeContentScreen(Screen):
    pass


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

        # PAYMENTS PAGE
        page_manager.add_widget(
            PaymentsScreen(name="payments")
        )

        # PROFILE PAGE
        page_manager.add_widget(
            ProfileScreen(name="profile")
        )

        page_manager.current = "home"