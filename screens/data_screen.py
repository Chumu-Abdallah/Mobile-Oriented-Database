# importing requirement kivy models
from kivy.lang import Builder 
# Builder is used to load and interpret Kivy Language (kv) code.
from kivy.uix.screenmanager import Screen
# Screen is the base class used to create application screen.
from kivy.properties import StringProperty, BooleanProperty
# StringProperty allow me to create relative string valiable.
# BooleanProperty allow me to create relative True/False Valiable.
from kivy.effects.scroll import ScrollEffect
from kivy.uix.scrollview import ScrollView
from kivy.factory import Factory

class SafeScrollEffect(ScrollEffect):
    # Prevent IndexError when scroll history is empty
    def update(self, val, t=None):
        if not self.history:
            self.start(val, t)
            return
        return super().update(val, t)
    # Prevent the same error when scrolling stops
    def stop(self, val, t=None):
        if not self.history:
            self.is_manual = False
            self.velocity = 0
            return
        return super().stop(val, t)
# Register custom scrolling effect for Kivy KV
Factory.register("SafeScrollEffect", cls=SafeScrollEffect)

class HorizontalOnlyScrollView(ScrollView):
    def on_scroll_start(self, touch, check_children=True):
        # Pass vertical mouse wheel to the parent ScrollView
        if 'button' in touch.profile:
            if touch.button in ('scrollup', 'scrolldown'):
                return False
        # Initialize gesture direction tracking
        touch.ud[self._get_uid('direction')] = {'dx': 0,'dy': 0,'vertical': False}
        return super().on_scroll_start(touch, check_children)
    def on_scroll_move(self, touch):
        key = self._get_uid('direction')
        state = touch.ud.get(key)
        if state is not None:
            if state['vertical']:
                return False
            state['dx'] += abs(touch.dx)
            state['dy'] += abs(touch.dy)
            # Detect vertical gesture
            if (
                state['dy'] > self.scroll_distance
                and state['dy'] > state['dx']
            ):
                state['vertical'] = True
                # Allow outer ScrollView to handle this gesture
                return False
        return super().on_scroll_move(touch)
    def on_scroll_stop(self, touch, check_children=True):
        key = self._get_uid('direction')
        state = touch.ud.get(key)
        # If vertical gesture was delegated to parent
        if state and state['vertical']:
            # Clean up this ScrollView's touch state
            self._touch = None
            touch.ud.pop(self._get_uid(), None)
            touch.ud.pop(key, None)
            return False
        touch.ud.pop(key, None)
        return super().on_scroll_stop(touch, check_children)
Factory.register("HorizontalOnlyScrollView",cls=HorizontalOnlyScrollView)

# Language user Interface
KV_DATA = """
#:import dp kivy.metrics.dp
#:import get_color_from_hex kivy.utils.get_color_from_hex

<DataScreen>:
    BoxLayout:
        orientation: "vertical"
        padding: dp(16)
        spacing: dp(12)
        canvas.before:
            Color:
                rgba: get_color_from_hex("#A8A8A8")
            Rectangle:
                pos: self.pos
                size: self.size

        BoxLayout:
            orientation: "vertical"
            padding: dp(16)
            spacing: dp(12)
            canvas.before:
                Color:
                    rgba: get_color_from_hex("#FFFFFF")
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [dp(10)]

            Label:
                text: root.heading
                font_size: "20sp"
                bold: True
                color: get_color_from_hex("#1E2A5A")
                size_hint_y: None
                height: dp(40)
                halign: "left"
                valign: "middle"
                text_size: self.size

            GridLayout:
                cols: 2
                spacing: dp(10)
                size_hint_y: None
                padding: dp(16), dp(0)
                height: dp(60) if root.show_subpages else 0
                opacity: 1 if root.show_subpages else 0
                disabled: not root.show_subpages
                Button:
                    text: "Coursework"
                    font_size:  min(dp(18), self.width * 0.12)
                    text_size: self.size
                    size: dp(115), dp(45)
                    halign: "center"
                    valign: "middle"
                    height: dp(45)
                    background_normal: ""
                    background_down: ""
                    background_color: 0, 0, 0, 0
                    color: 1, 1, 1, 1
                    on_release: app.show_data("coursework")
                    canvas.before:
                        Color:
                            rgba: get_color_from_hex("#3B5998")
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [dp(12)]
            
                    canvas.after:
                        Color:
                            rgba: get_color_from_hex("#3B5998")
                        Line:
                            width: dp(0.8)
                            rounded_rectangle:[self.x, self.y, self.width, self.height, dp(12)]   
                Button:
                    text: "Semester Result"
                    text_size: self.size
                    halign: "center"
                    valign: "middle"
                    font_size: min(dp(18), self.width * 0.12)
                    size: dp(115), dp(45)
                    height: dp(45)
                    background_normal: ""
                    background_down: ""
                    background_color: 0, 0, 0, 0
                    color: 1, 1, 1, 1
                    on_release: app.show_data("examination_results")
                    canvas.before:
                        Color:
                            rgba: get_color_from_hex("#3B5998")
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [dp(12)]
                    canvas.after:
                        Color:
                            rgba: get_color_from_hex("#3B5998")
                        Line:
                            width: dp(0.8)
                            rounded_rectangle:[self.x, self.y, self.width, self.height, dp(12)]   
                

            # SCROLLVIEW CONNECT ALL
            ScrollView:
                id: outer_scroll
                do_scroll_x: False
                do_scroll_y: True
                size_hint: 1, 1
                bar_width: dp(4)
                scroll_type: ['content', 'bars']
                scroll_distance: dp(5)
                scroll_wheel_distance: dp(60)
                effect_cls: "SafeScrollEffect"
                    
                BoxLayout:
                    id: table_box
                    orientation: "vertical"
                    spacing: dp(10)
                    size_hint_y: None
                    height: self.minimum_height
                    padding: dp(0), dp(0), dp(0), dp(10)

            
                    Label:
                        text: root.content
                        markup: True
                        color: get_color_from_hex("#1E2A5A")
                        font_size: "15sp"
                        size_hint_x: 1
                        size_hint_y: None
                        text_size: self.width, None
                        height: 0 if root.show_subpages else self.texture_size[1] + dp(20)
                        opacity: 0 if root.show_subpages else 1
                        disabled: root.show_subpages
                        halign: "left"
                        valign: "top"

                    # TABLE Of COURSEWORK, RESULT AND TIMETABLE CREATED HERE
                    HorizontalOnlyScrollView:
                        id: table_scroll
                        do_scroll_x: True
                        do_scroll_y: False
                        size_hint: 1, None
                        scroll_type: ['content', 'bars']
                        height: root.ids.table_content_box.minimum_height if root.heading in ["My Timetable", "Examination Results", "Coursework", "Semester Results"] else (0 if root.heading in ["Payments", "Examination Number"] else dp(400))
                        opacity: 0 if root.heading == "Payments" else 1
                        bar_width: dp(4)

                        BoxLayout:
                            id: table_content_box
                            size_hint: None, None
                            width: self.minimum_width
                            orientation: "vertical"
                            spacing: dp(2)
                            size_hint_y: None
                            height: self.minimum_height
                            padding: dp(0), dp(5), dp(0), dp(5)

                    # PAYMENTS TABLE - CONTAINER
                    ScrollView:
                        id: payments_scroll
                        do_scroll_x: False
                        do_scroll_y: True
                        size_hint: 1, None
                        height: dp(400) if root.heading == "Payments" else 0
                        opacity: 1 if root.heading == "Payments" else 0
                        disabled: root.heading != "Payments"
                        bar_width: 0
                        scroll_type: ['bars', 'content']

                        BoxLayout:
                            id: payments_table_box
                            orientation: "vertical"
                            size_hint: 1, None
                            height: self.minimum_height
                            spacing: dp(2)
                            padding: dp(0), dp(5), dp(0), dp(5)
                                
                                        

                    Button:
                        text: "Generate Payment Control Number"
                        size_hint_y: None
                        height: dp(44)
                        opacity: 1 if root.show_payment_action else 0
                        disabled: not root.show_payment_action
                        on_release: app.make_payment_request()

                    Button:
                        text: "Download PDF"
                        size_hint_y: None
                        height: dp(44)
                        background_normal: ""
                        background_color: get_color_from_hex("#A50000")
                        color: get_color_from_hex("#FFFFFF")
                        opacity: 1 if root.show_pdf else 0
                        disabled: not root.show_pdf
                        on_release: app.download_pdf()

                    Label:
                        text: root.status
                        color: get_color_from_hex("#1A6A2A")
                        font_size: "14sp"
                        size_hint_y: None
                        height: dp(35)
                        halign: "center"
                        valign: "middle"
                        text_size: self.size
"""


Builder.load_string(KV_DATA)


class DataScreen(Screen):

    heading = StringProperty("")
    content = StringProperty("")
    status = StringProperty("")

    show_pdf = BooleanProperty(False)
    show_payment_action = BooleanProperty(False)
    show_subpages = BooleanProperty(False)


class ResultsScreen(DataScreen):
    heading = StringProperty("Results")


class PaymentsScreen(DataScreen):
    heading = StringProperty("Payments")


class ProfileScreen(DataScreen):
    heading = StringProperty("Profile")


class CoursesScreen(DataScreen):
    heading = StringProperty("Courses")


class ExamNumberScreen(DataScreen):
    heading = StringProperty("Exam Number")


class IDScreen(DataScreen):
    heading = StringProperty("Student ID")