from kivy.core.window import Window
Window.icon = "logo.png"
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from database.db import Database
from screens.login_screen import LoginScreen
from screens.dashboard_screen import DashboardScreen
from services.pdf_service import (create_exam_permit,create_payment_receipt)
from screens.login_screen import SplashScreen, LoginScreen
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line, Ellipse
from kivy.uix.button import Button
from kivy.uix.floatlayout    import FloatLayout
from kivy.uix.modalview import ModalView
from kivy.animation import Animation
from kivy.uix.popup import Popup 
from kivy.properties import NumericProperty, BooleanProperty
from services.gps_service import GPSService
from kivy.clock import Clock
import webbrowser


class DrawIcon(Widget):
    progress = NumericProperty(0)
    success = BooleanProperty(True)
    def __init__(self, success=True, **kwargs):
        super().__init__(**kwargs)
        self.success = success
        self.bind(pos=self.draw, size=self.draw, progress=self.draw)
        #self.draw()
    def draw(self, *args):
        self.canvas.clear()
        with self.canvas:
            if self.success:
                Color(0.1, 0.7, 0.2, 1)
            else:
                Color(0.85, 0.1, 0.1, 1)
            Line(circle=(self.center_x, self.center_y, min(self.width, self.height)/2 - 4), width=3)
            cx, cy = self.center_x, self.center_y
            r = min(self.width, self.height) / 2
            if self.success:
                p1 = (cx - r*0.45, cy)
                p2 = (cx - r*0.05, cy - r*0.35)
                p3 = (cx + r*0.5, cy + r*0.35)
                t1 = min(self.progress * 2, 1)
                x1 = p1[0] + (p2[0]-p1[0])*t1
                y1 = p1[1] + (p2[1]-p1[1])*t1
                Line(points=[p1[0], p1[1], x1, y1], width=3, cap='round', joint='round')
                if self.progress > 0.5:
                    t2 = (self.progress - 0.5) * 2
                    x2 = p2[0] + (p3[0]-p2[0])*t2
                    y2 = p2[1] + (p3[1]-p2[1])*t2
                    Line(points=[p2[0], p2[1], x2, y2], width=3, cap='round', joint='round')
            else:
                p1 = (cx - r*0.35, cy + r*0.35)
                p2 = (cx + r*0.35, cy - r*0.35)
                p3 = (cx + r*0.35, cy + r*0.35)
                p4 = (cx - r*0.35, cy - r*0.35)
                t1 = min(self.progress * 2, 1)
                Line(points=[p1[0], p1[1], p1[0]+(p2[0]-p1[0])*t1, p1[1]+(p2[1]-p1[1])*t1], width=3, cap='round', joint='round')
                if self.progress > 0.5:
                    t2 = (self.progress - 0.5) * 2
                    Line(points=[p3[0], p3[1], p3[0]+(p4[0]-p3[0])*t2, p3[1]+(p4[1]-p3[1])*t2], width=3, cap='round', joint='round')        


class StudentManagementApp(App):
    def build(self):
        self.title = "ISMS"
        self.icon = "logo.png"
        self.db = Database()

        self.current_student = None
        self.current_view = ""
        self.current_payment_id = None

        sm = ScreenManager()
        sm.add_widget(SplashScreen(name="splash"))
        sm.add_widget(LoginScreen())
        sm.add_widget(DashboardScreen())
        sm.current = "splash"
        return sm

    def get_dashboard(self):
        return self.root.get_screen("dashboard")

    def get_page_manager(self):
        return self.get_dashboard().ids.page_manager

    def show_home(self):
        self.current_view = ""
        pm = self.get_page_manager()
        pm.current = "home"
        home_screen = pm.get_screen("home")
        home_screen.start_typing()
        
    def show_notice(self, message, success=False):
        box = BoxLayout(orientation="vertical", padding=[dp(20), dp(12)], spacing=dp(8))
        with box.canvas.before:
            Color(1, 1, 1, 1)
            rect = Rectangle(size=box.size, pos=box.pos)
        box.bind(size=lambda *a: setattr(rect, 'size', box.size), pos=lambda *a: setattr(rect, 'pos', box.pos))
        icon = DrawIcon(success=success, size_hint=(None, None), size=(dp(65), dp(65)), pos_hint={"center_x": 0.5})
        title = Label(text="Success" if success else "Failed", font_size="22sp", bold=True, color=(0.2, 0.2, 0.2, 1), size_hint_y=None, height=dp(30))
        msg = Label(text=message, font_size="17sp", color=(0.3,0.3,0.3,1), size_hint_y=None, height=dp(30))  # haline="cernter", valine="middle"))
        msg.bind(width=lambda instance, value: setattr(instance, "text_size", (value, None)))
        msg.bind(texture_size=lambda instance, value: setattr(instance, "height", value[1] + dp(10)))
        msg.halign = "center"
        msg.valign = "middle"
        btn = Button(text="OK", size_hint=(None, None), size=(dp(90), dp(40)), pos_hint={"center_x": 0.5}, background_normal="", background_color=(0.12, 0.45,0.095,1), color=(1,1,1,1), bold=True)
        box.add_widget(icon)
        box.add_widget(title)
        box.add_widget(msg)
        box.add_widget(btn)
        popup = Popup(title="", content=box, size_hint=(0.89, None), height=dp(280), auto_dismiss=False, separator_height=0)
        btn.bind(on_release=lambda *a: popup.dismiss())
        popup.open()    
        Animation(progress=1, duration=1, t="out_quad").start(icon)
        Animation(opacity=1, duration=0.6).start(title)
        Animation(opacity=1, duration=0.6).start(msg)
        Animation(opacity=1, duration=0.6).start(btn)

        

    def show_data(self, section):
        s = self.current_student
        if s is None:
            return
        pm = self.get_page_manager()
        self.current_view = section
        screen_name = section
        if section == "examination":
            screen_name = "examination"
        elif section == "coursework":
            screen_name = "coursework"
        elif section == "id":
            screen_name = "id"

        screen = pm.get_screen(screen_name)
        pm.current = screen_name
        screen.status = ""
        screen.show_pdf = False
        screen.show_payment_action = False
        screen.show_subpages = False

        if section == "profile":
            screen.heading = "Student Profile"
            screen.content = (
                f"[b]Full name:[/b] {s['full_name']}\n"
                f"[b]Registration number:[/b] {s['reg_no']}\n"
                f"[b]Programme:[/b] {s['programme']}\n"
                f"[b]Department:[/b] {s['department']}\n"
                f"[b]Academic year:[/b] {s['academic_year']}\n"
                f"[b]Semester:[/b] {s['semester']}"
            )

        elif section == "id":
            screen.heading = "Student ID"
            screen.content = (
                f"[b]Full name:[/b] {s['full_name']}\n\n"
                f"[b]Registration number:[/b] {s['reg_no']}\n\n"
                f"[b]Programme:[/b] {s['programme']}\n\n"
                f"[b]Department:[/b] {s['department']}"
            )


        elif section == "examination":
            screen.heading = "Examination Number"
            screen.show_pdf = True
            screen.show_subpages = False
            screen.content = "Your examination permit is ready. Click Download PDF."

        elif section == "courses":
            screen.heading = "My Courses"
            rows = self.db.get_courses(s["id"])
            screen.content = "\n\n".join([
                f"[b]{r['course_code']}[/b] — "
                f"{r['course_name']} ({r['semester']})"
                for r in rows
            ]) or "No course records."

        elif section == "coursework":
            screen.heading = "Coursework"
            rows = self.db.get_coursework(s["id"])
            screen.ids.table_box.clear_widgets()
            screen.content = ""
            screen.show_subpages = True

            # HEADER
            header = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(40), spacing=dp(2))
            for txt, w, hal in [("No", 0.10, "center"), ("Module", 0.30, "left"), ("Assessment", 0.35, "left"), ("Total", 0.25, "center")]:
                lbl = Label(text=txt, bold=True, color=(1, 1, 1, 1), size_hint_x=w, halign=hal, valign="middle")
                lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                header.add_widget(lbl)
            with header.canvas.before:
                Color(0.11, 0.16, 0.35, 1)
                h_rect = Rectangle(pos=header.pos, size=header.size)
            header.bind(pos=lambda *a: setattr(h_rect, 'pos', header.pos))
            header.bind(size=lambda *a: setattr(h_rect, 'size', header.size))
            screen.ids.table_box.add_widget(header)

            for i, r in enumerate(rows, start=1):
                assessments = [
                    ("Test", str(r['test'])),
                    ("Individual", str(r['assignment'])),
                    ("Group", str(r['practical'])),
                ]
                row_h = len(assessments) * dp(25) + dp(10)
                row = BoxLayout(orientation="horizontal", size_hint_y=None, height=row_h, spacing=dp(2))

                no_lbl = Label(text=str(i), color=(0.11, 0.16, 0.35, 1), size_hint_x=0.10, halign="center", valign="middle")
                no_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                row.add_widget(no_lbl)

                somo_lbl = Label(text=r['course_name'], bold=True, color=(0.11, 0.16, 0.35, 1), size_hint_x=0.30, halign="left", valign="middle")
                somo_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                row.add_widget(somo_lbl)

                assess_box = BoxLayout(orientation="vertical", size_hint_x=0.35, spacing=dp(2))
                for name, mark in assessments:
                    a_lbl = Label(text=f"{name} - {mark}", color=(0.11, 0.16, 0.35, 1), halign="left", valign="middle", size_hint_y=None, height=dp(25))
                    a_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                    assess_box.add_widget(a_lbl)
                row.add_widget(assess_box)

                total_lbl = Label(text=str(r['total']), bold=True, font_size="18sp", color=(0.11, 0.16, 0.35, 1), size_hint_x=0.25, halign="center", valign="middle")
                total_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                row.add_widget(total_lbl)

                screen.ids.table_box.add_widget(row)

                line = Widget(size_hint_y=None, height=dp(1))
                with line.canvas.before:
                    Color(0.85, 0.85, 0.85, 1)
                    l_rect = Rectangle(pos=line.pos, size=line.size)
                line.bind(pos=lambda *a, rr=l_rect, w=line: setattr(rr, 'pos', w.pos))
                line.bind(size=lambda *a, rr=l_rect, w=line: setattr(rr, 'size', w.size))
                screen.ids.table_box.add_widget(line)

            screen.status = f"Masomo {len(rows)} yamepatikana"
                
        elif section == "examination_results":
            screen.heading = "Examination Results"
            rows = self.db.get_results(s["id"])
            screen.ids.table_box.clear_widgets()
            screen.content = ""
            screen.show_subpages = True

            # HEADER - No | Module | Grade
            header = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(40), spacing=dp(2))
            for txt, w, hal in [("No", 0.12, "center"), ("Module", 0.58, "left"), ("Grade", 0.30, "center")]:
                lbl = Label(text=txt, bold=True, color=(1, 1, 1, 1), size_hint_x=w, halign=hal, valign="middle")
                lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                header.add_widget(lbl)
            with header.canvas.before:
                Color(0.11, 0.16, 0.35, 1)
                h_rect = Rectangle(pos=header.pos, size=header.size)
            header.bind(pos=lambda *a: setattr(h_rect, 'pos', header.pos))
            header.bind(size=lambda *a: setattr(h_rect, 'size', header.size))
            screen.ids.table_box.add_widget(header)

            if not rows:
                lbl_empty = Label(text="No examination results.", color=(1, 0, 0, 1), size_hint_y=None, height=dp(40), halign="center", valign="middle")
                lbl_empty.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                screen.ids.table_box.add_widget(lbl_empty)
            else:
                for i, r in enumerate(rows, start=1):
                    row = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(40), spacing=dp(2))

                    no_lbl = Label(text=str(i), color=(0.11, 0.16, 0.35, 1), size_hint_x=0.12, halign="center", valign="middle")
                    no_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                    row.add_widget(no_lbl)

                    module_lbl = Label(text=f"{r['course_code']} - {r['course_name']}", color=(0.11, 0.16, 0.35, 1), size_hint_x=0.58, halign="left", valign="middle")
                    module_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                    row.add_widget(module_lbl)

                    grade_lbl = Label(text=str(r['grade']), bold=True, font_size="16sp", color=(0.11, 0.16, 0.35, 1), size_hint_x=0.30, halign="center", valign="middle")
                    grade_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                    row.add_widget(grade_lbl)
                    screen.ids.table_box.add_widget(row)

                    line = Widget(size_hint_y=None, height=dp(1))
                    with line.canvas.before:
                        Color(0.85, 0.85, 0.85, 1)
                        l_rect = Rectangle(pos=line.pos, size=line.size)
                    line.bind(pos=lambda *a, rr=l_rect, w=line: setattr(rr, 'pos', w.pos))
                    line.bind(size=lambda *a, rr=l_rect, w=line: setattr(rr, 'size', w.size))
                    screen.ids.table_box.add_widget(line)
            screen.status = f"Modules {len(rows)} zimepatikana"

            
        elif section == "results":
            screen.heading = "Semester Results"

            rows = self.db.get_results(s["id"])

            screen.content = "\n\n".join([
                f"[b]{r['course_code']} — {r['course_name']}[/b]\n"
                f"Coursework: {r['coursework']} | "
                f"Examination: {r['exam_mark']} | "
                f"Total: {r['total']} | "
                f"Grade: {r['grade']}"
                for r in rows
            ]) or "No results published."
            screen.show_subpages = True

        elif section == "payments":
            screen.heading = "Payments"
            screen.show_subpages = False
            screen.show_payment_action = False
            screen.show_pdf = False
            screen.ids.payments_table_box.clear_widgets()
            screen.content = ""

            from kivy.core.window import Window
            
            # responsive screen
            FS = max(7, min(14, Window.width * 0.025))
            ROW_H = max(dp(20), Window.width * 0.09)

            # Responsive table
            def update_responsive(*args):
                global FS, ROW_H
                FS = max(7, min(14, Window.width * 0.025))
                ROW_H = max(dp(20), Window.width * 0.09)

                for widget in screen.ids.payments_table_box.walk():
                    if isinstance(widget, Label):
                     widget.font_size = FS
                    elif isinstance(widget, Button):
                        widget.font_size = max(7, FS * 0.65)
                    if isinstance(widget, BoxLayout):
                        if widget.height > dp(1):
                            widget.height = ROW_H

            # ---OBTAIN DATA FROM THE REAL TABLE---
            # 1. from students - s 
            level_txt = f"{s.get('academic_year','')} - {s.get('semester','')}".strip(" - ")
            if not level_txt:
                level_txt = "Level 7 Year 2"

            # 2. From fee_structures
            total_fees = 0
            try:
                conn = getattr(self.db, "conn", None) or getattr(self.db, "connection", None) or getattr(self.db, "db", None)
                cur = conn.cursor()
                cur.execute("SELECT total_fee FROM fee_structures WHERE student_id=?", (s["id"],))
                r = cur.fetchone()
                if r:
                    total_fees = float(r[0])
            except Exception as e:
                print("fee_structures error:", e)

            # 3. From payments
            reqs = []
            try:
                cur.execute("SELECT control_number, amount, status, created_at FROM payments WHERE student_id=? ORDER BY created_at ASC", (s["id"],))
                reqs = cur.fetchall()
            except Exception as e:
                print("payments error:", e)

            # --- BANNER - Level from students ---
            banner = BoxLayout(orientation="horizontal", size_hint_y=None, height=ROW_H, padding=dp(10))
            banner_lbl = Label(text=level_txt, bold=True,  font_size=FS, color=(1, 1, 1, 1), halign="center", valign="middle")
            banner_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
            banner.add_widget(banner_lbl)
            with banner.canvas.before:
                Color(0.55, 0.05, 0.08, 1)
                b_rect = Rectangle(pos=banner.pos, size=banner.size)
            banner.bind(pos=lambda *a: setattr(b_rect, 'pos', banner.pos))
            banner.bind(size=lambda *a: setattr(b_rect, 'size', banner.size))
            screen.ids.payments_table_box.add_widget(banner)

            # --- HEADER ---
            header = BoxLayout(orientation="horizontal", size_hint_y=None, height=ROW_H, spacing=dp(2))
            for txt, w, hal in [("TYPE", 0.32, "left"), ("DEBIT", 0.22, "center"), ("CREDIT", 0.22, "center"), ("BALANCE", 0.24, "center")]:
                lbl = Label(text=txt, bold=True,font_size=FS, color=(0.11, 0.16, 0.35, 1), size_hint_x=w, halign=hal, valign="middle")
                lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                header.add_widget(lbl)
            screen.ids.payments_table_box.add_widget(header)

            def add_line():
                line = Widget(size_hint=(1, None), height=dp(1))
                with line.canvas.before:
                    Color(0.6, 0.6, 0.6, 1)
                    l_rect = Rectangle(pos=line.pos, size=line.size)
                line.bind(pos=lambda *a, rr=l_rect, w=line: setattr(rr, 'pos', w.pos))
                line.bind(size=lambda *a, rr=l_rect, w=line: setattr(rr, 'size', w.size))
                screen.ids.payments_table_box.add_widget(line)


            def add_row(type_txt, debit_txt, credit_txt, balance_txt, bold=False):
                row = BoxLayout(orientation="horizontal",size_hint=(1, None),height=ROW_H,spacing=dp(2))
                for txt, w, hal in [(type_txt, 0.32, "left"),(debit_txt, 0.22, "center"),(credit_txt, 0.22, "center"),(balance_txt, 0.24, "center")]:
                    lbl = Label(text=txt,bold=bold,font_size=FS,color=(0.11, 0.16, 0.35, 1),size_hint_x=w,halign=hal,valign="middle")
                    lbl.bind(size=lambda inst, *a:setattr(inst, 'text_size', inst.size))
                    row.add_widget(lbl)
                # add row once
                screen.ids.payments_table_box.add_widget(row)
                add_line()

            # --- TUITION FEE kutoka fee_structures.total_fee ---
            balance = -total_fees
            add_row("Tuition Fee", f"{total_fees:.0f}", "", f"{balance:.0f}")
            # --- MALIPO kutoka payments ---
            total_paid = 0
            for ctrl, amt, status, created in reqs:
                amt = float(amt)
                # Kama unataka hesabu tu zilizolipwa, badilisha hapa kuwa: if status == "PAID"
                total_paid += amt
                balance += amt
                add_row(str(ctrl), "", f"{amt:.0f}", f"{balance:.0f}")

            # --- BUTTON ---
            btn_box = BoxLayout(orientation="horizontal", size_hint_y=None,  height=ROW_H + dp(16), padding=[dp(20), dp(5), dp(20), dp(5)])
            btn = Button(text="Generate Control Number", font_size=FS, background_normal="", background_color=(0.12, 0.16, 0.65, 1), color=(1, 1, 1, 1), bold=True)
            btn.bind(on_release=lambda *a: self.make_payment_request())
            btn_box.add_widget(btn)
            screen.ids.payments_table_box.add_widget(btn_box)
            add_line()
            # --- TOTAL ---
            add_row("Total", "", f"{total_paid:.0f}", f"{balance:.0f}", bold=True)
            screen.status = f"Balance: TZS {abs(balance):.0f}"

        #STUDENT TIMETABLE
        elif section == "timetable":
            # Set the timetable page heading
            screen.heading = "My Timetable"
            screen.show_pdf = False
            screen.show_payment_action = False
            screen.show_subpages = False
            screen.ids.table_content_box.clear_widgets()
            screen.content = ""

            # Get timetable records for the logged-in student - kutoka kwenye DB, kwa kozi yake tu
            rows = self.db.get_timetable(s["id"])
            if not rows:
                screen.content = "No timetable found for your registered courses."
            else:
                # --- MUDA WA TIMETABLE KAMA IAA ---
                DAY_START = 7.0
                DAY_END = 20.0
                TOTAL = DAY_END - DAY_START

                def time_to_float(t):
                    try:
                        h, m = str(t).split(":")[:2]
                        return int(h) + int(m) / 60.0
                    except:
                        return DAY_START

                DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

                # Panga masomo kwa siku husika
                lessons_by_day = {d: [] for d in DAYS}
                for r in rows:
                    day = str(r["day"]).strip().capitalize()
                    if day in lessons_by_day:
                        lessons_by_day[day].append(r)

                # --- HEADER: DAY | 07:00 08:00 09:00 ... 20:00 ---
                header = BoxLayout(orientation="horizontal", size_hint=(None, None), width=dp(1150), height=dp(36), spacing=dp(1))
                day_h = Label(text="DAY", bold=True, color=(1,1,1,1), size_hint_x=0.15, halign="center", valign="middle")
                day_h.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                header.add_widget(day_h)
                time_area = BoxLayout(orientation="horizontal", size_hint_x=0.85, spacing=dp(0))
                for h in range(7, 22):
                    tl = Label(text=f"{h:02d}:00", bold=True, font_size="10sp", color=(1,1,1,1), halign="center", valign="middle", size_hint_x=1.0/TOTAL)
                    time_area.add_widget(tl)
                header.add_widget(time_area)
                with header.canvas.before:
                    Color(0.11, 0.16, 0.35, 1)
                    hr = Rectangle(pos=header.pos, size=header.size)
                header.bind(pos=lambda *a: setattr(hr, 'pos', header.pos))
                header.bind(size=lambda *a: setattr(hr, 'size', header.size))
                screen.ids.table_content_box.add_widget(header)
                screen.ids.table_content_box.size_hint_x = None
                screen.ids.table_content_box.width = dp(1150)

                # ---DAY ROW 1 ---
                for day in DAYS:
                    row = BoxLayout(orientation="horizontal", size_hint=(None, None), width=dp(1150), height=dp(175), spacing=dp(1))

                    # 1. ONE DAY LEFT
                    day_box = BoxLayout(orientation="horizontal", size_hint_x=0.15)
                    day_lbl = Label(text=day.upper(), bold=True, color=(1,1,1,1), halign="center", valign="middle")
                    day_lbl.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                    day_box.add_widget(day_lbl)
                    with day_box.canvas.before:
                        Color(0.11, 0.16, 0.35, 1)
                        d_rect = Rectangle(pos=day_box.pos, size=day_box.size)
                    day_box.bind(pos=lambda *a, rr=d_rect, w=day_box: setattr(rr, 'pos', w.pos))
                    day_box.bind(size=lambda *a, rr=d_rect, w=day_box: setattr(rr, 'size', w.size))
                    row.add_widget(day_box)

                    # 2. LESSON AREA
                    area = BoxLayout(orientation="horizontal", size_hint_x=0.85, spacing=dp(1))
                    with area.canvas.before:
                        Color(0.96, 0.96, 0.96, 1)
                        bg = Rectangle(pos=area.pos, size=area.size)
                    area.bind(pos=lambda *a, rr=bg, w=area: setattr(rr, 'pos', w.pos))
                    area.bind(size=lambda *a, rr=bg, w=area: setattr(rr, 'size', w.size))
                    day_lessons = sorted(lessons_by_day[day], key=lambda x: time_to_float(x["start_time"]))
                    cursor = DAY_START

                    for r in day_lessons:
                        signed = self.db.have_sign(s["id"], r["id"])
                        attendance_status = "Signed" if signed else "Not signed yet"

                        # POSITION
                        start = max(time_to_float(r["start_time"]), DAY_START)
                        end = min(time_to_float(r["end_time"]), DAY_END)
                        if end <= start:
                            continue
                        w_pos = max((end - start) / TOTAL, 0.12)
                        

                        # CARD OF LESSON
                        gap = (start - cursor) / TOTAL
                        if gap > 0.01:
                            area.add_widget(Widget(size_hint_x=gap))
                        card = BoxLayout(orientation="vertical", padding=dp(6), spacing=dp(1),
                                        size_hint_x=w_pos)
                        l1 = Label(text=f"{r['start_time']} - {r['end_time']}", bold=True, font_size="11sp", color=(0.55, 0.05, 0.08, 1), halign="center", valign="middle", size_hint_y=None, height=dp(18))
                        l1.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                        card.add_widget(l1)
                        l2 = Label(text=f"{r['course_code']} - {r['subject']}", bold=True, font_size="11sp", color=(0.11, 0.16, 0.35, 1), halign="center", valign="middle", size_hint_y=None, height=dp(28))
                        l2.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                        card.add_widget(l2)
                        l3 = Label(text=f"Lecturer: {r['lecturer'] or 'Not assigned'}", font_size="10sp", color=(0.11, 0.16, 0.35, 1), halign="center", valign="middle", size_hint_y=None, height=dp(18))
                        l3.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                        card.add_widget(l3)
                        l4 = Label(text=f"Room: {r['room'] or 'Not assigned'}", font_size="10sp", color=(0.11, 0.16, 0.35, 1), halign="center", valign="middle", size_hint_y=None, height=dp(18))
                        l4.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                        card.add_widget(l4)
                        l5 = Label(text=f"Attendance: {attendance_status}", font_size="10sp", color=(0.4, 0.4, 0.4, 1), halign="center", valign="middle", size_hint_y=None, height=dp(18))
                        l5.bind(size=lambda inst, *a: setattr(inst, 'text_size', inst.size))
                        card.add_widget(l5)

                        # BUTTON OF SIGN
                        sign_btn = Button(
                            text="SIGNED" if signed else "Sign Attendance",
                            size_hint=(1, None),
                            height=dp(32),
                            background_normal="",
                            background_color=(0.1, 0.6, 0.2, 1) if signed else (0.12, 0.16, 0.65, 1),
                            color=(1, 1, 1, 1),
                            bold=True,
                            font_size=14,
                            halign="center",
                            valign="middle",
                            shorten=True,
                            shorten_from="right",
                            disabled=signed
                        )

                        # CHANGE FONT SIZE
                        def resize_button_text(btn, *args):
                            btn.font_size = max(7, min(14, btn.width * 0.5))
                            btn.text_size = (max(1, btn.width - dp(8)), btn.height)

                        # BUTTON
                        sign_btn.bind(size=resize_button_text)

                        # ADD FONT SIZE
                        resize_button_text(sign_btn)

                        # SING ATTENDANCE
                        sign_btn.bind(
                            on_press=lambda btn, lesson_id=r["id"]:
                            self.sign_for_lesson(lesson_id, -3.3869, 36.6830)
                        )

                        # ADD BUTTON INTO CARD
                        card.add_widget(sign_btn)
                        with card.canvas.before:
                            Color(0.95, 0.85, 0.85, 1)
                            cr = Rectangle(pos=card.pos, size=card.size)
                        card.bind(pos=lambda *a, rr=cr, w=card: setattr(rr, 'pos', w.pos))
                        card.bind(size=lambda *a, rr=cr, w=card: setattr(rr, 'size', w.size))
                        area.add_widget(card)
                        #cursor = end
                        cursor = max(cursor, end)

                    if cursor < DAY_END:
                        area.add_widget(Widget(size_hint_x=(DAY_END - cursor) / TOTAL))
                    row.add_widget(area)
                    screen.ids.table_content_box.add_widget(row)
                    line = Widget(size_hint_y=None, height=dp(1))
                    with line.canvas.before:
                        Color(0.7, 0.7, 0.7, 1)
                        lr = Rectangle(pos=line.pos, size=line.size)
                    line.bind(pos=lambda *a, rr=lr, w=line: setattr(rr, 'pos', w.pos))
                    line.bind(size=lambda *a, rr=lr, w=line: setattr(rr, 'size', w.size))
                    screen.ids.table_content_box.add_widget(line)
            screen = pm.get_screen(screen_name)
            pm.current = screen_name
            screen.status = ""
            
    
    # SIGN STUDENT ATTENDANCE
    def sign_for_lesson(self, timetable_id, latitude, longitude):
        s = self.current_student
        if s is None:
            return
        try:
            success, message = self.db.sign(s["id"],timetable_id,latitude,longitude,s["full_name"])
            self.show_data("timetable")
            screen = self.get_page_manager().get_screen("timetable")
            screen.status = message
            self.show_notice(message, success=success)  # <- MPYA
        except Exception as exc:
            screen = self.get_page_manager().get_screen("timetable")
            screen.status = str(exc)
            self.show_notice(str(exc), success=False)  # <- MPYA

    def make_payment_request(self):
        payment_id, control = self.db.create_payment(self.current_student["id"],100000)
        self.current_payment_id = payment_id
        self.show_data("payments")
        screen = self.get_page_manager().get_screen("payments")
        screen.status = (
            f"Demo payment request created: {control} (TZS 100,000)")

    def download_pdf(self):
        s = self.current_student
        if s is None:
            return
        try:
            if self.current_view == "examination":
                rows = self.db.get_exam(s["id"])
                if not rows:
                    raise ValueError("No examination number is available.")
                path = create_exam_permit(s, rows)
            elif self.current_view == "payments":
                rows = self.db.get_payments(s["id"])
                if not rows:
                    raise ValueError("No payment record is available.")
                path = create_payment_receipt(s, rows[0])

            else:
                raise ValueError("PDF is available on Examination or Fees & Payments pages.")
            screen = self.get_page_manager().current_screen
            screen.status = f"PDF created: {path}"

        except Exception as exc:
            screen = self.get_page_manager().current_screen
            screen.status = str(exc)

    
    # CHANGE PASSWORD
    def change_password(self,current_password,new_password,confirm_password):
        # Get the currently logged-in student
        s = self.current_student

        # Check whether a student is logged in
        if s is None:
            return False, "Please log in first."

        # Check whether all password fields are filled
        if not current_password or not new_password or not confirm_password:
            return False, "Please fill in all password fields."
        # Check the minimum password length
        if len(new_password) < 8:
            return False, "New password must contain at least 8 characters."

        # Check whether the new passwords match
        if new_password != confirm_password:
            return False, "New passwords do not match."

        # Prevent using the same password again
        if current_password == new_password:
            return False, "New password must be different."

        # Update the password through the database
        success, message = self.db.change_password(s["id"],current_password,new_password)
        return success, message

    # LINK E-LEANING TO THE APP
    def eleaning(self):
        try:
            webbrowser.open("https://elearning.iaa.ac.tz")
        except Exception as e:
            return f"failed to open E-leaning: {e}" 

    # LINK TO ISMS    
    def oas(self):
        try:
            webbrowser.open("https://students.iaa.ac.tz")
        except Exception as e:
            return f"failed to open ISMS: {e}" 

    # LINK TO UNIVERSIT WEB
    def iaa_web(self):
        try:
            webbrowser.open("https://iaa.act.tz")
        except Exception as e:
            return f"failed to open IAA web: {e}"


    # LOGOUT TO THE APP
    def logout(self):
        self.current_student = None
        self.current_view = ""
        d = self.get_dashboard()
        d.welcome = ""
        d.reg_no = ""
        d.programme_name = ""
        d.academic_year = ""
        d.semester = ""
        self.root.current = "login"

    def on_stop(self):
        self.db.close()

if __name__ == "__main__":
    StudentManagementApp().run()
