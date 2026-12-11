import flet as ft
import random
import secrets
import asyncio
import json
import os
import jdatetime
from datetime import timedelta

# ================================================================
# 📁 توابع ذخیره و بازیابی آرشیو
# ================================================================
ARCHIVE_FILE = "archive.json"

def load_archive():
    try:
        if os.path.exists(ARCHIVE_FILE):
            with open(ARCHIVE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception as e:
        print(f"خطا در خواندن آرشیو: {e}")
    return {}

def save_archive(archive_data):
    try:
        with open(ARCHIVE_FILE, "w", encoding="utf-8") as f:
            json.dump(archive_data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"خطا در ذخیره آرشیو: {e}")

# ================================================================
# 🎨 پالت رنگی
# ================================================================
C = {
    "bg": "#fff7ed", "surface": "#ffffff", "surface_alt": "#fff1e6",
    "text": "#1c1917", "text_mid": "#57534e", "text_dim": "#a8a29e",
    "primary": "#f97316", "primary_hover": "#fb923c", "primary_soft": "#ffedd5",
    "primary_dark": "#c2410c", "accent": "#db2777", "accent_soft": "#fce7f3",
    "success": "#16a34a", "success_soft": "#dcfce7", "danger": "#e11d48",
    "danger_soft": "#ffe4e6", "border": "#fed7aa", "border_strong": "#fdba74",
}

NAME_PALETTE = [
    ("#f97316", "#ffedd5"), ("#ec4899", "#fce7f3"), ("#8b5cf6", "#ede9fe"),
    ("#06b6d4", "#cffafe"), ("#22c55e", "#dcfce7"), ("#ef4444", "#fee2e2"),
    ("#eab308", "#fef9c3"), ("#3b82f6", "#dbeafe"), ("#14b8a6", "#ccfbf1"),
    ("#a855f7", "#f3e8ff"), ("#f43f5e", "#ffe4e6"), ("#84cc16", "#ecfccb"),
]

WIN_MESSAGES = ["🎯 برنده شد!", "🏆 تبریک!", "⭐ انتخاب شد!", "✨ عالی بود!", "🎉 آفرین!", "👏 موفق باشی!", "🌟 درخشیدی!", "🎊 چه شانسی!"]

# ================================================================
# 🎯 داده‌ها
# ================================================================
classes = {
    "پایه ۱": ["امیررضا املی", "پایا اسماعیلی", "فراز افضلی", "محمدجواد اکبری", "فواد التجایی", "عرفان انتظاری", "سید پرهام بهرامی", "حسام ترابی", "مهران ثقی", "رادین جلالی", "آرمین جوادیان", "سید محمدرهام حسینی", "علیرضا حقی", "رادین خاکپور", "سهیل رحیمی", "بهراد رستمی", "امیرعلی زمانی", "صدرا سالاریه", "امیر محمد سلیمانی", "امیرعلی شیخی", "صدرا عباسی", "دانیال عبدالحمیدی", "امیرعلی عماری", "محمدحسین غلام علم داری", "آرتین فرزان نهاد", "بردیا فرنیا", "مسیحا فیاض", "رادین فیروزمند", "سانیار فیض‌الهی", "پرهام مقصودی", "رادین مهریزی", "سیدمحمدرضا میرسعیدی"],
    "پایه ۲": ["امیرحسین آسیابانی", "پارسا آهاری", "فرید اکبری", "طاها برزویی", "نیکان پژهافر", "آریا جنگروی", "آرش حیاتی", "پارسا دارستانی", "امیرحسین دانشور", "دانیال رحیمی", "ویهان رضائیان", "رهان زارع", "عرفان سبحانی", "نیکان سپاه‌پوش", "سید پرهام سیدین", "آرشا شاهرضایی", "محمد طاها شجری", "آرتام ضرغامی", "رهام عاروان", "پارسا عباس‌زاده", "پرهام عباس‌زاده", "ایلیا عباسی", "آرمین عظیمی", "پرهام عیسی‌آبادی", "پویان غلامیان", "فرهام فرهادی", "مهراد محسنی کبیر", "سید محمد پرهام موسوی", "محمد مبین میرزابابایی ", "محمد فاضل ناظری", "محمد طاها نجاتی", "یاسین نویزی"],
    "پایه ۳": ["یاسین آینه‌ساز", "سید مهراد احمدی", "پویان اکبری", "اردن ایزدی‌ دوست", "امیرعلی باطبی", "بهراد بخشیان", "سید یاسین بشری", "پویان پرنیان", "شایان پلویی", "بهینا ترابی", "آرمان حاجی امیدی", "فرزان حامد", "سیدعلی حسینی", "بهراد خوش‌خوان", "مهرداد دادمهر", "رضا رفیعی", "مانی زارع‌رستگار", "علیرضا سنگسری", "محمدآرتین شهبازخانی", "بنیامین صدیقی", "طاها صفرزاده", "آراد طاهری", "امیرحسین عسگری", "شایان فاتح دریانی", "بنیامین فروغی", "نویان کریمی", "محمدرضا کریمی‌نژاد", "علیرضا گلیج", "سام مافی", "مانی مظاهری", "مانی مهری", "پدرام میرزاپور", "پارسا میرزایی", "رهام نورانی امید"],
    "پایه ۴": ["امیرعلی ابوترابی", "ابوالفضل بابانژاد", "پارسا بابایی", "محمدصدرا پورعباسی", "مانی پیشواری", "محمد متین ترحمی", "امیرمحمد ترکمان", "آرتین جمره", "نیکان حسنی", "بهراد حسینی", "رادین دانا", "بهراد دانشور", "مهراد رضوان‌خواه", "امیرعلی زارع", "رادین زهدی شیران", "ماهان سیر", "علی شفیعی", "سید محمد سام صفوی", "امیرعلی عسکری", "پارسا عقیله", "سیدطاها علی‌اکبرزاده", "آرتین عموزاده", "میثاق فلاحی", "پویا قاسمی", "امیرعلی قرصی", "نیکان قرینه", "مهدیار کشاورزان", "محمدامین کنگانی", "ایلیا مشاری", "عرشیا مشاری", "رادین مهدی‌نظر", "سید مهام میربابایی", "علی نامه‌آور", "علیرضا واعظی"]
}

original_order = {cls: list(classes[cls]) for cls in classes}

SETTINGS_PASSWORD = "فواد@اهنی#قفل"

# ================================================================
# 🚀 برنامه اصلی
# ================================================================
def main(page: ft.Page):
    page.title = "🎯 انتخاب تصادفی"
    page.rtl = True
    page.bgcolor = C["bg"]
    page.window_width = 800
    page.window_height = 900
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.fonts = {"Vazir": "https://raw.githubusercontent.com/rastikerdar/vazirmatn/master/fonts/ttf/Vazirmatn-Bold.ttf"}
    page.theme = ft.Theme(font_family="Vazir")

    # متغیرهای اصلی
    current_class = [list(classes.keys())[0]]
    check_vars = {cls: {s: False for s in classes[cls]} for cls in classes}
    last_winners = {cls: None for cls in classes}
    hidden_students = {cls: set() for cls in classes} # دانش‌آموزان حذف‌شده
    settings_mode = ["normal"]
    manual_weights = {cls: {s: 100 for s in classes[cls]} for cls in classes}
    teacher_stars = {cls: {s: 0 for s in classes[cls]} for cls in classes}
    is_spinning = [False]
    star_archive = load_archive()

    def hex_to_rgb(h):
        h = h.lstrip("#")
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

    def rgb_to_hex(r, g, b):
        return f"#{r:02x}{g:02x}{b:02x}"

    def blend(c1, c2, t):
        r1, g1, b1 = hex_to_rgb(c1)
        r2, g2, b2 = hex_to_rgb(c2)
        return rgb_to_hex(int(r1 + (r2 - r1) * t), int(g1 + (g2 - g1) * t), int(b1 + (b2 - b1) * t))

    # --- عناصر رابط کاربری ---
    result_text = ft.Text("", size=20, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER)
    delete_btn = ft.Button("🗑️ حذف انتخاب‌شده از لیست", bgcolor=C["danger_soft"], color=C["danger"], visible=False)
    student_list = ft.ListView(spacing=4, expand=True)
    count_text = ft.Text("", size=12, color=C["text_mid"])

    # --- لایه شفاف ---
    overlay = ft.Container(expand=True, bgcolor=ft.Colors.TRANSPARENT, visible=False)
    def close_result(e=None):
        result_text.value = ""
        delete_btn.visible = False
        overlay.visible = False
        page.update()
    overlay.on_click = close_result

    # --- رندر لیست ---
    def render_students():
        student_list.controls.clear()
        cls = current_class[0]
        for i, s in enumerate(classes[cls]):
            if s in hidden_students[cls]: # پنهان کردن دانش‌آموزان حذف‌شده
                continue
            color, light = NAME_PALETTE[i % len(NAME_PALETTE)]
            is_selected = check_vars[cls][s]
            bg_color = light if is_selected else C["surface"]
            border_color = color if is_selected else C["border"]
            text_color = color if is_selected else C["text"]
            check_icon = ft.Icon(ft.Icons.CHECK, color="white", size=18) if is_selected else ft.Icon(ft.Icons.CIRCLE_OUTLINED, color=color, size=18)
            card = ft.Container(
                content=ft.Row([
                    ft.Container(width=6, height=40, bgcolor=color, border_radius=3),
                    check_icon,
                    ft.Text(s, size=18, weight=ft.FontWeight.BOLD if is_selected else ft.FontWeight.NORMAL, color=text_color, expand=True, text_align=ft.TextAlign.RIGHT),
                    ft.Text(f"#{i+1}", size=12, color=C["text_dim"]),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor=bg_color,
                border=ft.Border.all(2 if is_selected else 1, border_color),
                border_radius=ft.BorderRadius.all(12),
                padding=10, margin=ft.Margin.only(bottom=4),
                on_click=lambda e, c=cls, st=s: toggle_student(c, st)
            )
            student_list.controls.append(card)
        update_count()
        page.update()

    def toggle_student(cls, student):
        if student in hidden_students[cls]: return # اگر پنهان است کاری نکن
        check_vars[cls][student] = not check_vars[cls][student]
        render_students()

    def update_count():
        cls = current_class[0]
        n = sum(1 for s in classes[cls] if check_vars[cls][s] and s not in hidden_students[cls])
        total_visible = len(classes[cls]) - len(hidden_students[cls])
        count_text.value = f"{n} از {total_visible} انتخاب‌شده"
        page.update()

    # --- دکمه‌های بالا ---
    def toggle_all(state):
        cls = current_class[0]
        for s in classes[cls]:
            if s not in hidden_students[cls]:
                check_vars[cls][s] = state
        last_winners[cls] = None
        render_students()

    def restore_all(e):
        cls = current_class[0]
        hidden_students[cls].clear()
        last_winners[cls] = None
        delete_btn.visible = False
        result_text.value = ""
        classes[cls] = list(original_order[cls])
        check_vars[cls] = {s: False for s in classes[cls]}
        manual_weights[cls] = {s: 100 for s in classes[cls]}
        teacher_stars[cls] = {s: 0 for s in classes[cls]}
        settings_mode[0] = "normal"
        update_percent_row()
        render_students()

    def shuffle_students(e):
        cls = current_class[0]
        random.shuffle(classes[cls])
        render_students()

    # --- تنظیمات پیشرفته ---
    def open_advanced_settings(e):
        password_input = ft.TextField(label="رمز عبور", password=True, can_reveal_password=True, width=240, text_align=ft.TextAlign.CENTER)
        error_text = ft.Text("", color=C["danger"], size=12)

        def check_password(e=None):
            persian_digits = "۰۱۲۳۴۵۶۷۸۹"
            english_digits = "0123456789"
            translation_table = str.maketrans(persian_digits, english_digits)
            input_value = password_input.value.translate(translation_table)

            if input_value == SETTINGS_PASSWORD:
                page.pop_dialog()
                show_settings_dialog()
            else:
                error_text.value = "رمز عبور اشتباه است!"
                password_input.error_text = "رمز را دوباره بررسی کنید"
                page.update()

        password_dialog = ft.AlertDialog(
            modal=True, title=ft.Text("🔐 ورود به تنظیمات"),
            content=ft.Column([ft.Text("برای ورود، رمز عبور را وارد کنید:"), password_input, error_text], tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
            actions=[ft.Button("تأیید", bgcolor=C["primary"], color="white", on_click=check_password), ft.TextButton("انصراف", on_click=lambda e: page.pop_dialog())],
            actions_alignment=ft.MainAxisAlignment.CENTER,
        )
        page.show_dialog(password_dialog)

    def show_settings_dialog():
        def set_mode(mode):
            settings_mode[0] = mode
            page.pop_dialog()
            update_percent_row()
            render_students()

        settings_dialog = ft.AlertDialog(
            modal=True, title=ft.Text("تنظیمات پیشرفته"),
            content=ft.Column([
                ft.Text("حالت انتخاب اولویت", size=16, weight=ft.FontWeight.BOLD),
                ft.Button("💯 اولویت بر اساس توانایی (درصد)", bgcolor=C["primary"], color="white", width=300, on_click=lambda _: set_mode("manual_percent")),
                ft.Button("⭐ اولویت بر اساس انتخاب معلم (ستاره)", bgcolor=C["accent"], color="white", width=300, on_click=lambda _: set_mode("teacher_stars")),
                ft.Button("🔙 حالت عادی (بدون اولویت)", bgcolor=C["surface_alt"], color=C["text_mid"], width=300, on_click=lambda _: set_mode("normal")),
                ft.Divider(color=C["border"]),
                ft.Button("📝 ویرایش لیست دانش‌آموزان", bgcolor=C["surface_alt"], color=C["text"], width=300, on_click=lambda _: open_edit_students_dialog()),
                ft.Button("📅 آرشیو ستاره‌ها", bgcolor=C["surface_alt"], color=C["text"], width=300, on_click=lambda _: (page.pop_dialog(), show_archive_calendar(None))),
            ], tight=True, spacing=10),
            actions=[ft.TextButton("بستن", on_click=lambda _: page.pop_dialog())],
        )
        page.show_dialog(settings_dialog)

    def open_edit_students_dialog():
        cls = current_class[0]
        students_list = classes[cls]
        entries = []
        list_col = ft.Column(scroll=ft.ScrollMode.AUTO, height=400)

        for i, s in enumerate(students_list):
            tf = ft.TextField(value=s, expand=True, text_align=ft.TextAlign.RIGHT)
            delete_btn = ft.IconButton(icon=ft.Icons.DELETE, icon_color=C["danger"], on_click=lambda e, idx=i: delete_student(idx, entries, list_col))
            row = ft.Row([tf, delete_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
            entries.append(tf)
            list_col.controls.append(row)

        def add_student(e):
            new_tf = ft.TextField(value="", expand=True, text_align=ft.TextAlign.RIGHT, hint_text="نام جدید")
            entries.append(new_tf)
            idx = len(entries) - 1
            delete_btn = ft.IconButton(icon=ft.Icons.DELETE, icon_color=C["danger"], on_click=lambda e, idx=idx: delete_student(idx, entries, list_col))
            row = ft.Row([new_tf, delete_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
            list_col.controls.append(row)
            page.update()

        def delete_student(idx, entries_ref, list_col_ref):
            if 0 <= idx < len(entries_ref) and idx < len(list_col_ref.controls):
                entries_ref.pop(idx)
                list_col_ref.controls.pop(idx)
                for i, row in enumerate(list_col_ref.controls):
                    if len(row.controls) > 1:
                        row.controls[1].on_click = lambda e, idx=i: delete_student(idx, entries_ref, list_col_ref)
                page.update()

        def save_students(e):
            new_list = []
            for tf in entries:
                if tf.value.strip():
                    new_list.append(tf.value.strip())
            if not new_list:
                page.snack_bar = ft.SnackBar(ft.Text("لیست نمی‌تواند خالی باشد!"))
                page.snack_bar.open = True
                page.update()
                return
            classes[cls] = new_list
            original_order[cls] = list(new_list)
            check_vars[cls] = {s: check_vars[cls].get(s, False) for s in new_list}
            manual_weights[cls] = {s: manual_weights[cls].get(s, 100) for s in new_list}
            teacher_stars[cls] = {s: teacher_stars[cls].get(s, 0) for s in new_list}
            page.pop_dialog()
            render_students()
            page.snack_bar = ft.SnackBar(ft.Text("✅ لیست با موفقیت ویرایش شد."))
            page.snack_bar.open = True
            page.update()

        dialog = ft.AlertDialog(
            title=ft.Text(f"📝 ویرایش لیست - {cls}"),
            content=ft.Column([list_col, ft.Button("➕ افزودن دانش‌آموز", on_click=add_student, bgcolor=C["primary"], color="white", width=300)], spacing=10),
            actions=[ft.Button("💾 ذخیره تغییرات", bgcolor=C["success"], color="white", on_click=save_students), ft.TextButton("لغو", on_click=lambda _: page.pop_dialog())]
        )
        page.show_dialog(dialog)

    # --- تنظیم درصدها ---
    def open_manual_percent(e):
        cls = current_class[0]
        entries = {}

        def save_weights(e):
            invalid = []
            for name, tf in entries.items():
                try:
                    val = int(tf.value)
                    if val < 1: raise ValueError
                    manual_weights[cls][name] = val
                except ValueError:
                    invalid.append(name)
            if invalid:
                page.snack_bar = ft.SnackBar(ft.Text(f"مقدار نامعتبر برای: {', '.join(invalid)}"))
                page.snack_bar.open = True
                page.update()
                return
            page.pop_dialog()

        list_col = ft.Column(scroll=ft.ScrollMode.AUTO, height=400)
        for s in classes[cls]:
            if s in hidden_students[cls]: continue
            tf = ft.TextField(value=str(manual_weights[cls][s]), width=80, text_align=ft.TextAlign.CENTER, keyboard_type=ft.KeyboardType.NUMBER)
            entries[s] = tf
            list_col.controls.append(ft.Row([ft.Text(s, expand=True, text_align=ft.TextAlign.RIGHT), tf], alignment=ft.MainAxisAlignment.SPACE_BETWEEN))

        dialog = ft.AlertDialog(title=ft.Text(f"درصد اولویت - {cls}"), content=list_col, actions=[ft.Button("ذخیره و بستن", bgcolor=C["success"], color="white", on_click=save_weights)])
        page.show_dialog(dialog)

    # --- منطق قرعه‌کشی ---
    def pick_random(e):
        if is_spinning[0]: return
        close_result()
        cls = current_class[0]
        if settings_mode[0] == "teacher_stars" and last_winners[cls] is not None:
            ask_stars(cls)
        else:
            do_pick(cls)

    def ask_stars(cls):
        prev_winner = last_winners[cls]
        stars_val = [0]

        def set_star(val):
            stars_val[0] = val
            for i, btn in enumerate(star_btns):
                btn.icon = ft.Icons.STAR if i < val else ft.Icons.STAR_BORDER
                btn.icon_color = C["accent"] if i < val else C["text_dim"]
            page.update()

        star_btns = []
        star_row = ft.Row(alignment=ft.MainAxisAlignment.CENTER)
        for i in range(4):
            btn = ft.IconButton(icon=ft.Icons.STAR_BORDER, icon_color=C["text_dim"], icon_size=40, on_click=lambda e, v=i+1: set_star(v))
            star_btns.append(btn)
            star_row.controls.append(btn)

        def save_and_pick(e):
            if stars_val[0] > 0:
                today_str = jdatetime.date.today().strftime("%Y/%m/%d")
                if today_str not in star_archive:
                    star_archive[today_str] = []
                star_archive[today_str].append({"name": prev_winner, "stars": stars_val[0]})
                save_archive(star_archive)
                
                # اگر پنهان نیست، وزنش را ذخیره کن
                if prev_winner not in hidden_students[cls]:
                    teacher_stars[cls][prev_winner] = stars_val[0]
            
            page.pop_dialog()
            do_pick(cls)

        def skip(e):
            page.pop_dialog()
            do_pick(cls)

        dialog = ft.AlertDialog(
            title=ft.Text(f"عملکرد {prev_winner} چگونه بود؟"), 
            content=star_row, 
            actions=[
                ft.Button("ثبت و انتخاب بعدی", bgcolor=C["primary"], color="white", on_click=save_and_pick), 
                ft.TextButton("بی‌خیال", on_click=skip)
            ]
        )
        page.show_dialog(dialog)

    async def do_pick_async(cls):
        # انتخاب از بین تمام دانش‌آموزان تیک‌خورده (چه پنهان چه آشکار)
        selected = [s for s in classes[cls] if check_vars[cls][s]]
        
        if not selected:
            result_text.value = "⚠️ هیچ دانش‌آموزی تیک نخورده!"
            result_text.color = C["danger"]
            page.update()
            return
            
        weights = []
        for s in selected:
            if settings_mode[0] == "manual_percent":
                w = manual_weights[cls].get(s, 100)
            elif settings_mode[0] == "teacher_stars":
                stars = teacher_stars[cls].get(s, 0)
                if stars == 4: w = 20
                elif stars == 3: w = 40
                elif stars == 2: w = 70
                elif stars == 1: w = 100
                else: w = 60
            else:
                w = 100
            weights.append(max(1, w))

        winner = random.choices(selected, weights=weights, k=1)[0]
        last_winners[cls] = winner
        wi = classes[cls].index(winner) if winner in classes[cls] else 0
        wcolor, _ = NAME_PALETTE[wi % len(NAME_PALETTE)]
        fun_msg = secrets.choice(WIN_MESSAGES)
        is_spinning[0] = True

        for count in range(24):
            if is_spinning[0] is False: break
            fake = random.choice(selected)
            prefix = "🎲" * ((count // 8) + 1)
            result_text.value = f"{prefix} {fake}"
            result_text.color = C["text"]
            page.update()
            await asyncio.sleep(0.04 + (count * 0.01))

        result_text.value = f"{fun_msg}\n🏆 {winner} 🏆\n━━━━━━━━━━━━━━━\nاز بین {len(selected)} نفر"
        result_text.color = wcolor
        result_text.size = 24
        delete_btn.visible = True
        page.update()

        for i in range(6):
            result_text.color = blend(wcolor, "#ffffff", 0.4) if i % 2 == 0 else wcolor
            result_text.size = 26 if i % 2 == 0 else 24
            page.update()
            await asyncio.sleep(0.1)

        result_text.color = wcolor
        result_text.size = 24
        overlay.visible = True
        page.update()
        is_spinning[0] = False

    def do_pick(cls):
        page.run_task(do_pick_async, cls)

    def remove_winner(e):
        cls = current_class[0]
        w = last_winners[cls]
        if w:
            hidden_students[cls].add(w) # پنهان کردن
            check_vars[cls][w] = False
            last_winners[cls] = None
            delete_btn.visible = False
            result_text.value = ""
            overlay.visible = False
            render_students()

    # --- توابع آرشیو ---
    def cleanup_old_archive():
        today = jdatetime.date.today()
        thirty_days_ago = today - timedelta(days=30)
        keys_to_remove = []
        for date_str in list(star_archive.keys()):
            try:
                parts = date_str.split("/")
                d = jdatetime.date(int(parts[0]), int(parts[1]), int(parts[2]))
                if d < thirty_days_ago:
                    keys_to_remove.append(date_str)
            except: pass
        for key in keys_to_remove:
            del star_archive[key]
        save_archive(star_archive)

    def show_archive_calendar(e):
        cleanup_old_archive()
        calendar_col = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO, height=400)
        today = jdatetime.date.today()
        persian_months = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
        calendar_col.controls.append(ft.Text(f"📅 آرشیو ۳۰ روز اخیر", size=16, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER))
        days_row = ft.Row(alignment=ft.MainAxisAlignment.CENTER, wrap=True, spacing=5)
        
        for i in range(30):
            day = today - timedelta(days=i)
            date_str = day.strftime("%Y/%m/%d")
            has_archive = date_str in star_archive
            day_num = day.day
            month_name = persian_months[day.month - 1]
            
            def make_click_handler(d_str, has_data):
                def handler(e):
                    if has_data:
                        show_archive_day(d_str)
                return handler

            btn = ft.Container(
                content=ft.Column([
                    ft.Text(str(day_num), size=14, weight=ft.FontWeight.BOLD),
                    ft.Text(month_name[:3], size=10, color=C["text_mid"])
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=0),
                width=60, height=70,
                bgcolor=C["primary"] if has_archive else C["surface_alt"],
                border_radius=10, alignment=ft.Alignment.CENTER,
                on_click=make_click_handler(date_str, has_archive)
            )
            days_row.controls.append(btn)
        calendar_col.controls.append(days_row)
        dialog = ft.AlertDialog(title=ft.Text("📅 آرشیو ستاره‌ها"), content=calendar_col, actions=[ft.TextButton("بستن", on_click=lambda _: page.pop_dialog())])
        page.show_dialog(dialog)

    def show_archive_day(date_str):
        day_data = star_archive.get(date_str, [])
        list_col = ft.Column(scroll=ft.ScrollMode.AUTO, height=300, spacing=5)
        if not day_data:
            list_col.controls.append(ft.Text("هیچ ستاره‌ای در این روز ثبت نشده است.", color=C["text_mid"]))
        else:
            for item in day_data:
                name = item["name"]
                stars = item["stars"]
                star_icons = "⭐" * stars
                list_col.controls.append(
                    ft.Row([
                        ft.Text(name, expand=True, text_align=ft.TextAlign.RIGHT),
                        ft.Text(star_icons, color=C["accent"])
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
                )
        page.pop_dialog()
        dialog = ft.AlertDialog(
            title=ft.Text(f"⭐ ستاره‌های {date_str}"),
            content=list_col,
            actions=[ft.TextButton("بازگشت", on_click=lambda _: (page.pop_dialog(), show_archive_calendar(None)))]
        )
        page.show_dialog(dialog)

    # --- ساخت تب‌ها ---
    class_tabs = ft.Row(alignment=ft.MainAxisAlignment.CENTER, wrap=True, spacing=10)
    tab_buttons = {}

    def change_class(cls_name):
        current_class[0] = cls_name
        for name, btn in tab_buttons.items():
            if name == cls_name:
                btn.bgcolor = C["primary"]
                btn.color = "#ffffff"
            else:
                btn.bgcolor = C["surface"]
                btn.color = C["text_mid"]
        page.update()
        render_students()

    for cls_name in reversed(list(classes.keys())):
        btn = ft.Button(content=cls_name, bgcolor=C["surface"], color=C["text_mid"], on_click=lambda e, c=cls_name: change_class(c), style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)))
        tab_buttons[cls_name] = btn
        class_tabs.controls.append(btn)

    tab_buttons[current_class[0]].bgcolor = C["primary"]
    tab_buttons[current_class[0]].color = "#ffffff"

    # --- چیدمان نهایی ---
    header = ft.Column([
        ft.Row([
            ft.Text("🎯 انتخاب تصادفی", size=28, weight=ft.FontWeight.BOLD, color=C["primary"], expand=True),
            ft.IconButton(ft.Icons.SETTINGS, icon_color=C["text_mid"], icon_size=30, on_click=open_advanced_settings)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Text("دانش‌آموزان را انتخاب کن", size=14, color=C["text_mid"]),
    ], spacing=0)

    top_actions = ft.Row([
        ft.Button("✗ پاک", bgcolor=C["danger_soft"], color=C["danger"], on_click=lambda _: toggle_all(False)),
        ft.Button("✓ همه", bgcolor=C["success_soft"], color=C["success"], on_click=lambda _: toggle_all(True)),
        ft.Button("↪ بازگردانی", bgcolor=C["primary_soft"], color=C["primary_dark"], on_click=restore_all),
        ft.Button("🔀 به‌هم‌ریختن", bgcolor=C["accent_soft"], color=C["accent"], on_click=shuffle_students),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, wrap=True)

    percent_row = ft.Row([], alignment=ft.MainAxisAlignment.CENTER, spacing=20)

    def update_percent_row():
        percent_row.controls.clear()
        if settings_mode[0] == "manual_percent":
            percent_row.controls.append(ft.Button("📊 درصدها", bgcolor=C["accent_soft"], color=C["accent"], on_click=open_manual_percent))
            percent_row.controls.append(count_text)
        else:
            percent_row.controls.append(count_text)
        page.update()

    main_content = ft.Container(
        content=ft.Column([
            header,
            ft.Divider(color=C["border"]),
            class_tabs,
            top_actions,
            percent_row,
            ft.Container(content=student_list, expand=True, bgcolor=C["surface"], border_radius=10, padding=10),
            ft.Container(
                content=ft.Stack([result_text, overlay], expand=True),
                height=150,
                alignment=ft.Alignment.CENTER,
            ),
            delete_btn,
            ft.Button("🎲 انتخاب تصادفی", bgcolor=C["primary"], color="white", height=60, on_click=pick_random, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)))
        ], spacing=15, expand=True),
        bgcolor=C["surface"], padding=20, border_radius=15, expand=True
    )

    page.add(main_content)
    delete_btn.on_click = remove_winner
    update_percent_row()
    render_students()

if __name__ == "__main__":
    ft.run(main)
