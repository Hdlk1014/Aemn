from highrise import *
from highrise.models import *
from asyncio import run as arun
from flask import Flask
from threading import Thread
from highrise.__main__ import *
try:
    from emotes import *
except ImportError:
    print("⚠️ تحذير: ملف emotes.py غير موجود")
    emote_mapping = {}
    secili_emote = {}

    def get_emotes_help():
        return "📝 قائمة الحركات غير متاحة حالياً"

try:
    from welcome_messages import get_random_welcome, get_special_welcome
except ImportError:
    print("⚠️ تحذير: ملف welcome_messages.py غير موجود")

    def get_random_welcome():
        return "أهلاً وسهلاً! 🌟"

    def get_special_welcome(username):
        return f"مرحباً بالمستخدم المميز! 👑"

try:
    from jokes import get_random_joke, get_funny_response
except ImportError:
    print("⚠️ تحذير: ملف jokes.py غير موجود")

    def get_random_joke():
        return "😄 لماذا لا يشرب البرمجيون الشاي؟ لأنهم يفضلون Java! ☕"

    def get_funny_response():
        return "😂 هاهاهاها! نكتة جميلة!"

try:
    from questions import get_random_question, get_praise_message, check_answer
except ImportError:
    print("⚠️ تحذير: ملف questions.py غير موجود")

    def get_random_question():
        return {
            'question': 'ما هو 2 + 2؟',
            'answer': '4',
            'alternatives': ['اربعة', 'four']
        }

    def get_praise_message():
        return "🎉 ممتاز! إجابة صحيحة!"

    def check_answer(user_answer, correct_answer, alternatives):
        user_answer_lower = user_answer.lower().strip()
        return (user_answer_lower == correct_answer.lower() or
                any(alt.lower() == user_answer_lower for alt in alternatives))

try:
    from compatibility import calculate_compatibility, generate_compatibility_report
except ImportError:
    print("⚠️ تحذير: ملف compatibility.py غير موجود")

    def calculate_compatibility(pos1, pos2):
        return random.randint(10, 100)

    def generate_compatibility_report(user1, user2, percentage):
        return {
            'percentage': percentage,
            'message': f"نسبة التوافق بين {user1} و {user2} هي {percentage}%!",
            'elements': ['الموقع', 'الطاقة', 'الشخصية'],
            'advice': 'استمروا في التواصل الإيجابي!'
        }

try:
    from chatbot_responses import get_chatbot_response
except ImportError:
    print("⚠️ تحذير: ملف chatbot_responses.py غير موجود")

    def get_chatbot_response(message):
        if 'بوت' in message.lower():
            return "🤖 مرحباً! أنا البوت المساعد. كيف يمكنني مساعدتك؟"
        return None

    def check_follow_command(message):
        follow_keywords = ['الحقني', 'تعال', 'اتبعني']
        if any(keyword in message.lower() for keyword in follow_keywords):
            return "🚶‍♂️ سأتبعك!"
        return None

    def get_busy_rejection():
        return "😅 عذراً، أنا مشغول حالياً مع شخص آخر!"

try:
    from ai_brain import ai_brain
except ImportError:
    print("⚠️ تحذير: ملف ai_brain.py غير موجود")
    ai_brain = None

try:
    from vip_system import vip_system
except ImportError:
    print("⚠️ تحذير: ملف vip_system.py غير موجود")
    vip_system = None

try:
    from gold_tip_system import gold_tip_system
except ImportError:
    print("⚠️ تحذير: ملف gold_tip_system.py غير موجود")
    gold_tip_system = None

try:
    from color_system import ColorSystem
    color_system = ColorSystem()
except ImportError:
    print("⚠️ تحذير: ملف color_system.py غير موجود، نظام الألوان لن يعمل")
    color_system = None

try:
    from admin_system import admin_system
except ImportError:
    print("⚠️ تحذير: ملف admin_system.py غير موجود")
    admin_system = None

try:
    from settings_system import settings_system
except ImportError:
    print("⚠️ تحذير: ملف settings_system.py غير موجود")
    settings_system = None

try:
    from emote_manager import emote_manager
except ImportError:
    print("⚠️ تحذير: ملف emote_manager.py غير موجود")
    emote_manager = None

try:
    from room_system import room_system
except ImportError:
    print("⚠️ تحذير: ملف room_system.py غير موجود")
    room_system = None

import random
import asyncio
import time
import json
import os
import math
from datetime import datetime

class Bot(BaseBot):
    def __init__(self):
        super().__init__()
        self.emote_looping = False
        self.user_emote_loops = {}
        self.loop_task = None
        self.is_teleporting_dict = {}
        self.following_user = None
        self.following_user_id = None
        self.kus = {}
        self.user_positions = {}
        self.position_tasks = {}
        self.floss_looping = False
        self.following_username = None
        self.following_task = None
        self.swing_tasks = {}
        self.connection_retry_count = 0
        self.max_connection_retries = 10

        # نظام الأسئلة والحزازير
        self.current_question = None
        self.question_active = False
        self.question_task = None
        self.first_correct_answer = None

        # نظام التليبورت بالضغط الثلاثي
        self.user_clicks = {}  # تخزين آخر ضغطة لكل مستخدم
        self.triple_click_timeout = 3.0  # مهلة الضغط الثلاثي بالثواني
        self.teleport_distance_threshold = 1.0  # المسافة المسموحة بين الضغطات
        self.triple_click_teleport_enabled = True  # تفعيل/إيقاف النظام
        self.required_clicks = 3  # عدد الضغطات المطلوبة

        # نظام الذكاء الاصطناعي المحلي المحسن
        self.ai_learning_mode = True  # تفعيل التعلم الذكي

        # نظام حفظ أسماء المستخدمين
        self.user_real_names = self.load_user_real_names()

        # محفظة البوت
        self.bot_wallet = {"gold": 1000, "tips": 0}  # المحفظة الافتراضية

        # قائمة المستثنين من بعض الأوامر
        self.haricler = ["7_e", "7_e1", "0r4p", "1Sweetei1", "A.300", "llToll", "O.54", "H8BT", "J_20M", "Abo_Hadram"]

        # مصفوفة خاصة بالمستخدمين المميزين
        self.special_users = ["O.54", "1Sweetei1", "0r4p"]

        # قائمة المستخدمين المضافة من قبل المستخدمين المميزين
        self.user_list = self.load_user_list()

        # ملف سجل الطرد
        self.ban_log_file = "ban_logs.txt"
        if not os.path.exists(self.ban_log_file):
            with open(self.ban_log_file, 'w', encoding='utf-8') as f:
                f.write("سجل عمليات الطرد:\n\n")

        # أوامر خارجية (مواقع، تعديل أوامر، تفعيل/إيقاف)
        self.command_settings = self.load_command_settings()

        # نظام الهجوم المحسن
        self.attack_mode = False
        self.attack_target = None
        self.attack_target_username = None
        self.attack_task = None
        self.attack_frozen_users = {} # لتتبع المستخدمين المجمدين أثناء الهجوم
        self.attack_emotes = ["emote-superpunch", "emote-punch", "dance-breakdance", "emote-pose7"] # حركات القتال متاحة
        self.knockout_emotes = ["sit-relaxed", "emote-sad", "dance-weird"] # حركات الإغماء متاحة

        # الموقع الأصلي للبوت
        self.home_position = Position(19.5, 1.5, 15.5)

    def format_bot_message(self, message: str) -> str:
        """تنسيق رسائل البوت بإضافة كود اللون"""
        if color_system and hasattr(color_system, 'format_message'):
            return color_system.format_message(message)
        return message

    def log_ban_action(self, moderator: str, banned_user: str):
        """تسجيل عملية الطرد في الملف النصي"""
        try:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{current_time}] المشرف @{moderator} قام بطرد @{banned_user}\n"

            with open(self.ban_log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except Exception as e:
            print(f"خطأ في تسجيل عملية الطرد: {e}")

    def load_user_list(self):
        """تحميل قائمة المستخدمين من ملف JSON"""
        try:
            if os.path.exists('user_list.json'):
                with open('user_list.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل قائمة المستخدمين: {e}")
        return ["7_e", "1Sweetei1", "Abo_Hadram", "O.54"]

    def save_user_list(self):
        """حفظ قائمة المستخدمين إلى ملف JSON"""
        try:
            with open('user_list.json', 'w', encoding='utf-8') as f:
                json.dump(self.user_list, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ قائمة المستخدمين: {e}")

    def load_user_real_names(self):
        """تحميل أسماء المستخدمين الحقيقية من ملف JSON"""
        try:
            if os.path.exists('user_real_names.json'):
                with open('user_real_names.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل أسماء المستخدمين: {e}")
        return {}

    def save_user_real_names(self):
        """حفظ أسماء المستخدمين الحقيقية إلى ملف JSON"""
        try:
            with open('user_real_names.json', 'w', encoding='utf-8') as f:
                json.dump(self.user_real_names, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ أسماء المستخدمين: {e}")

    def save_bot_wallet(self):
        """حفظ محفظة البوت"""
        try:
            with open('bot_wallet.json', 'w', encoding='utf-8') as f:
                json.dump(self.bot_wallet, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ محفظة البوت: {e}")

    def load_bot_wallet(self):
        """تحميل محفظة البوت"""
        try:
            if os.path.exists('bot_wallet.json'):
                with open('bot_wallet.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل محفظة البوت: {e}")
        return {"gold": 1000, "tips": 0}

    def load_command_settings(self):
        """تحميل إعدادات الأوامر من ملف JSON"""
        try:
            if os.path.exists('command_settings.json'):
                with open('command_settings.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل إعدادات الأوامر: {e}")
        # الإعدادات الافتراضية
        return {
            "tess": {"enabled": True, "description": "حركة الأفعى (dotheworm)"},
            "بوكس": {"enabled": True, "description": "ملاكمة المستخدم"},
            "تسس": {"enabled": True, "description": "حركة الأفعى (dotheworm)"},
            "بوكس": {"enabled": True, "description": "ملاكمة المستخدم"},
            "teleport_triple_click": {"enabled": self.triple_click_teleport_enabled, "description": "التليبورت بالضغط الثلاثي"},
            "follow": {"enabled": True, "description": "تتبع المستخدم"},
            "kick": {"enabled": True, "description": "طرد المستخدم"},
            "freeze": {"enabled": True, "description": "تعليق المستخدم"},
            "unfreeze": {"enabled": True, "description": "تحرير المستخدم"},
            "swing": {"enabled": True, "description": "أرجحة مستمرة للمستخدم"},
            "switch": {"enabled": True, "description": "تبديل الأماكن مع مستخدم"},
            "random_teleport": {"enabled": True, "description": "نقل عشوائي للمستخدم"},
            "vip_system": {"enabled": vip_system is not None, "description": "نظام العضويات المميزة"},
            "gold_tip_system": {"enabled": gold_tip_system is not None, "description": "نظام الغولد والتيبس"},
            "custom_responses": {"enabled": True, "description": "نظام الردود المخصصة"},
            "questions": {"enabled": True, "description": "نظام الأسئلة والحزازير"},
            "compatibility": {"enabled": True, "description": "حساب التوافق"},
            "ai_brain": {"enabled": True, "description": "نظام الذكاء الاصطناعي المحلي"},
            "emotes": {"enabled": True, "description": "تشغيل الحركات"},
            "jokes": {"enabled": True, "description": "سرد النكت"},
            "welcome_messages": {"enabled": True, "description": "رسائل الترحيب"},
            "teleport_locations": {"enabled": True, "description": "مواقع التليبورت المحددة"},
        }

    def save_command_settings(self):
        """حفظ إعدادات الأوامر إلى ملف JSON"""
        try:
            with open('command_settings.json', 'w', encoding='utf-8') as f:
                json.dump(self.command_settings, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ إعدادات الأوامر: {e}")

    async def on_emote(self, user: User, emote_id: str, receiver: User | None) -> None:
        print(f"{user.username} استخدم إيموت: {emote_id}")

    async def on_start(self, session_metadata=None) -> None:
        print("🎉 البوتة ليان متصلة بنجاح وجاهزة للعمل! 🚀")

        try:
            # تغيير موقع الظهور إلى X:16.5, Y:0.5, Z:14.5
            await self.highrise.teleport(
                self.highrise.my_id, Position(17, 3.5, 9))
            print("✅ تم نقل البوتة ليان إلى الموقع الابتدائي")
        except Exception as e:
            print(f"⚠️ خطأ في نقل البوت: {e}")

        # تنظيف العضويات المنتهية عند البدء
        if vip_system:
            expired = vip_system.cleanup_expired_vips()
            if expired:
                print(f"🧹 تم تنظيف {len(expired)} عضوية منتهية")

        # بدء رقصة floss بعد تأخير
        await asyncio.sleep(3)
        await self.start_floss_loop()

        # بدء مهمة التنظيف الدورية
        if vip_system:
            asyncio.create_task(self.periodic_cleanup())

    async def start_floss_loop(self) -> None:
        """بدء حلقة رقصة floss مع معالجة محسنة للأخطاء"""
        self.floss_looping = True
        self.connection_retry_count = 0

        print("🕺 بدء حلقة رقصة floss...")

        # تأخير أولي للتأكد من استقرار الاتصال
        await asyncio.sleep(5)

        while self.floss_looping and self.connection_retry_count < self.max_connection_retries:
            try:
                # التحقق من حالة الاتصال قبل إرسال الحركة
                await self.highrise.send_emote("dance-floss")
                await asyncio.sleep(25)  # زيادة وقت الانتظار
                self.connection_retry_count = 0  # إعادة تعيين العداد عند النجاح

            except Exception as e:
                error_str = str(e).lower()
                if any(keyword in error_str for keyword in ["transport", "connection", "closing", "multilogin"]):
                    self.connection_retry_count += 1
                    wait_time = min(60, 10 * self.connection_retry_count)  # زيادة وقت الانتظار
                    print(f"⚠️ خطأ اتصال في floss، إعادة محاولة {self.connection_retry_count}/{self.max_connection_retries} خلال {wait_time}ث")
                    await asyncio.sleep(wait_time)
                    continue
                else:
                    print(f"❌ خطأ حرج في floss: {e}")
                    break

        if self.connection_retry_count >= self.max_connection_retries:
            print("⛔ تم الوصول للحد الأقصى من المحاولات، إيقاف floss")
            self.floss_looping = False

    async def stop_floss_loop(self) -> None:
        """إيقاف حلقة رقصة floss"""
        self.floss_looping = False
        print("⏹️ تم إيقاف رقصة floss")

    async def on_user_join(self, user: User, position: Position | AnchorPosition) -> None:
        """ترحيب محسن بالمستخدمين الجدد مع نظام VIP والمراحل"""
        try:
            # إرسال قلب ترحيبي لكل مستخدم
            try:
                await self.highrise.react("heart", user.id)
            except Exception as heart_error:
                print(f"خطأ في إرسال القلب الترحيبي: {heart_error}")

            # تحديث مستوى المستخدم (إضافة تفاعل للدخول)
            if vip_system:
                level_result = vip_system.add_interaction(user.username)
                if level_result.get("level_up"):
                    await asyncio.sleep(1)
                    await self.highrise.chat(self.format_bot_message(f"🎉 تهانينا @{user.username}!"))
                    await self.highrise.chat(self.format_bot_message(f"📈 ترقيت للمستوى {level_result['new_level']}!"))
                    await self.highrise.chat(self.format_bot_message(f"✨ {level_result['benefit']}"))

            # رسائل ترحيب خاصة مع إظهار حالة VIP
            vip_status = ""
            if vip_system and vip_system.is_vip(user.username):
                vip_info = vip_system.get_vip_info(user.username)
                vip_status = f" 👑 VIP ({vip_info['days_left']} يوم متبقي)"

            if user.username in ["7_e", "7_e1", "", "1Sweetei1"]:
                welcome_msg = get_special_welcome(user.username)
                formatted_message = self.format_bot_message(f"👑 @{user.username} {welcome_msg}{vip_status}")
                await self.highrise.chat(formatted_message)
            elif user.username == "SU.E7":
                formatted_message = self.format_bot_message(f"🚨 @{user.username} خلاص محدش يتحرك.. ادلبي دخل! 😎{vip_status}")
                await self.highrise.chat(formatted_message)
            elif user.username in ["Q.YN", "Abo_Hadram"]:
                formatted_message = self.format_bot_message(f"🇾🇪 @{user.username} أهلاً وسهلاً بابن الأحقاف! 🔥{vip_status}")
                await self.highrise.chat(formatted_message)
            elif user.username == "A.300":
                formatted_message = self.format_bot_message(f"💎 @{user.username} وصل سلووم! 🔥🫡{vip_status}")
                await self.highrise.chat(formatted_message)
            elif user.username == "Harely._._":
                formatted_message = self.format_bot_message(f"⭐ @{user.username} وصل المشرف هارلى! ♥️{vip_status}")
                await self.highrise.chat(formatted_message)
            elif user.username == "1Sweetei1":
                formatted_message = self.format_bot_message(f"🔥 @{user.username} الزعيم وصل! 🫡{vip_status}")
                await self.highrise.chat(formatted_message)
            elif user.username == "Mafia._.lord":
                formatted_message = self.format_bot_message(f"👑 @{user.username} وصل المشرف مافيا! ♥️{vip_status}")
                await self.highrise.chat(formatted_message)
            else:
                welcome_msg = get_random_welcome()
                real_name = self.user_real_names.get(user.username, "")
                name_display = f" ({real_name})" if real_name else ""
                formatted_message = self.format_bot_message(f"🌟 @{user.username}{name_display} {welcome_msg}{vip_status}")
                await self.highrise.chat(formatted_message)

            # إرسال إيموت ترحيبي
            try:
                # استخدام قائمة الحركات المتاحة
                welcome_emotes = ["wave", "hello", "bow", "happy", "celebrate"]
                emote_name = random.choice(welcome_emotes)
                if emote_name in emote_mapping:
                    emote_to_send = emote_mapping[emote_name]["value"]
                    await self.highrise.send_emote(emote_to_send, user.id)
            except Exception as emote_error:
                print(f"خطأ في إرسال الإيموت الترحيبي: {emote_error}")

        except Exception as e:
            print(f"خطأ في ترحيب المستخدم {user.username}: {e}")

    async def on_user_leave(self, user: User):
        """رسالة وداع للمستخدمين المغادرين"""
        user_id = user.id
        farewell_message = f"👋 @{user.username} وداعاً، نتمنى رجوعك قريباً! 😢"

        if user_id in self.user_emote_loops:
            await self.stop_emote_loop(user_id)

        # تنظيف بيانات الضغط المزدوج عند مغادرة المستخدم
        if user_id in self.user_clicks:
            del self.user_clicks[user_id]

        formatted_message = self.format_bot_message(farewell_message)
        await self.highrise.chat(formatted_message)

    async def on_user_move(self, user: User, position: Position | AnchorPosition) -> None:
        """معالج حركة المستخدمين - نظام التليبورت بالضغط الثلاثي"""
        try:
            # التحقق من أن المستخدم مخول لاستخدام التليبورت الثلاثي
            if not await self.is_triple_click_teleport_allowed(user):
                return

            # تحويل الموقع إلى Position إذا كان AnchorPosition
            if isinstance(position, AnchorPosition):
                return  # تجاهل AnchorPosition لأنها مواضع ثابتة

            current_time = time.time()
            user_id = user.id

            # التحقق من وجود ضغطات سابقة
            if user_id not in self.user_clicks:
                self.user_clicks[user_id] = []

            # إضافة الضغطة الجديدة
            self.user_clicks[user_id].append({
                'time': current_time,
                'position': position
            })

            # تنظيف الضغطات القديمة
            self.user_clicks[user_id] = [
                click for click in self.user_clicks[user_id]
                if current_time - click['time'] <= self.triple_click_timeout
            ]

            # فحص إذا تم إجراء 3 ضغطات في نفس المنطقة
            if len(self.user_clicks[user_id]) >= self.required_clicks:
                # التحقق من أن جميع الضغطات في نفس المنطقة تقريباً
                recent_clicks = self.user_clicks[user_id][-self.required_clicks:]
                all_in_range = True

                for i in range(1, len(recent_clicks)):
                    distance = self.calculate_distance(
                        recent_clicks[0]['position'],
                        recent_clicks[i]['position']
                    )
                    if distance > self.teleport_distance_threshold:
                        all_in_range = False
                        break

                if all_in_range:
                    # تنفيذ التليبورت
                    await self.execute_triple_click_teleport(user, position)
                    # حذف السجل بعد التليبورت
                    del self.user_clicks[user_id]

        except Exception as e:
            print(f"خطأ في معالج حركة المستخدم: {e}")

    def calculate_distance(self, pos1: Position, pos2: Position) -> float:
        """حساب المسافة بين موقعين"""
        try:
            return math.sqrt(
                (pos1.x - pos2.x) ** 2 +
                (pos1.y - pos2.y) ** 2 +
                (pos1.z - pos2.z) ** 2
            )
        except Exception as e:
            print(f"خطأ في حساب المسافة: {e}")
            return float('inf')

    async def is_triple_click_teleport_allowed(self, user: User) -> bool:
        """فحص إذا كان المستخدم مخول لاستخدام التليبورت الثلاثي"""
        return (self.triple_click_teleport_enabled and
                (user.username == "1Sweetei1" or
                 user.username in self.special_users or
                 user.username in self.user_list or
                 user.username in self.haricler))

    async def execute_triple_click_teleport(self, user: User, target_position: Position):
        """تنفيذ التليبورت بالضغط الثلاثي"""
        try:
            # تنفيذ التليبورت إلى الموقع المحدد
            await self.highrise.teleport(user.id, target_position)

            # رسالة تأكيد مع إيموت خاص
            await self.highrise.chat(self.format_bot_message(f"⚡ @{user.username} استخدم التليبورت الثلاثي السريع! 🌟✨"))

            # إضافة تأثير بصري (إيموت تليبورت)
            try:
                teleport_emotes = ["emote-teleporting", "emote-magic", "emote-float", "dance-tiktok10"]
                selected_emote = random.choice(teleport_emotes)
                await self.highrise.send_emote(selected_emote, user.id)
            except Exception as emote_error:
                print(f"خطأ في إرسال إيموت التليبورت: {emote_error}")

        except Exception as e:
            await self.highrise.chat(self.format_bot_message(f"❌ فشل في تنفيذ التليبورت لـ @{user.username}"))
            print(f"خطأ في التليبورت المزدوج: {e}")

    def get_commands_help(self):
        """قائمة شاملة بجميع الأوامر المتاحة"""
        return {
            "🏛️ أوامر الإدارة (المستخدمون المميزون فقط)": {
                "اضف @اسم_المستخدم": "إضافة مستخدم جديد إلى قائمة المصرح لهم",
                "حذف @اسم_المستخدم": "حذف مستخدم من قائمة المصرح لهم",
                "عرض القائمة": "عرض جميع المستخدمين في القائمة الخاصة",
                "kick @اسم_المستخدم": "طرد مستخدم من الغرفة"
            },
            "🎭 أوامر الحركات والرقص": {
                "اسم_الحركة": "تنفيذ حركة معينة (مثل: dance، wave، bow)",
                "rd / رقصات": "حركة عشوائية من المجموعة المختارة",
                "رقصني": "بدء حلقة حركات عشوائية مستمرة",
                "ss": "الجلوس بشكل مستمر (sit-idle-cute)",
                "stop / توقف / dur": "إيقاف الحركات المستمرة",
                "اسم_الحركة@اسم_المستخدم": "تنفيذ حركة مع مستخدم آخر بشكل مستمر",
                "فلوس @اسم_المستخدم": "مشاركة رقصة floss مع مستخدم آخر بشكل مستمر"
            },
            "📍 أوامر النقل والحركة": {
                "وسط": "النقل إلى وسط الغرفة",
                "فوق": "النقل إلى الأعلى",
                "تحت": "النقل إلى الأسفل",
                "k2": "النقل إلى موقع خاص",
                "تبع @اسم_المستخدم": "النقل بجانب مستخدم معين",
                "هات @اسم_المستخدم": "جلب مستخدم إليك (للمصرح لهم فقط)"
            },
            "💖 أوامر التفاعل": {
                "r": "إرسال قلوب لجميع المستخدمين (للمصرح لهم)",
                "h @اسم_المستخدم": "إرسال 20 قلب لمستخدم معين",
                "اسحر @اسم_المستخدم": "استخدام سحر التحريك النفسي",
                "تسس @اسم_المستخدم": "تنفيذ حركة الأفعى (dotheworm) على المستخدم",
                "بوكس @اسم_المستخدم": "ملاكمة المستخدم (SuperPunch + Stunned)"
            },
            "🎮 أوامر التحكم المتقدمة (للمصرح لهم)": {
                "علق @اسم_المستخدم": "تعليق مستخدم في موقعه ومنعه من الحركة",
                "حرر @اسم_المستخدم": "تحرير المستخدم المعلق والسماح له بالحركة",
                "ارجح @اسم_المستخدم": "بدء أرجحة لا نهائية للمستخدم",
                "وقف ارجحة @اسم_المستخدم": "إيقاف الأرجحة اللانهائية",
                "بدل @اسم_المستخدم": "تبديل الأماكن مع المستخدم",
                "-- @اسم_المستخدم": "نقل المستخدم لموقع عشوائي"
            },
            "🤖 أوامر خاصة بـ cut_e": {
                "تتبع @اسم_المستخدم": "بدء تتبع مستخدم معين",
                "ايقاف التتبع": "إيقاف تتبع المستخدم الحالي",
                "الحقني": "جعل البوت يتتبع cut_e",
                "توقف": "إيقاف تتبع cut_e"
            },
            "ℹ️ أوامر المعلومات والمساعدة": {
                "مساعدة / الاوامر": "عرض هذه القائمة",
                "ik @اسم_المستخدم": "عرض معلومات المستخدم",
                "rest": "جلسة استراحة لطيفة",
                "قل نكتة / نكتة": "سرد نكتة عربية مضحكة",
                "ليان روحي مكانك": "إرجاع البوت للموقع الأصلي"
            },
            "🎯 أوامر متنوعة": {
                "full rtp": "نقل عشوائي مستمر للمستخدم الحالي",
                "stop floss": "إيقاف رقصة floss (للمصرح لهم)",
                "+x/+y/+z أو -x/-y/-z + رقم": "تعديل الموقع بدقة"
            },
            "❓ أوامر الأسئلة والحزازير": {
                "اسألني / سؤال": "طرح سؤال عشوائي مع مهلة 30 ثانية للإجابة",
                "إيقاف السؤال": "إلغاء السؤال الحالي (للمصرح لهم)"
            },
            "💕 أوامر التوافق والعلاقات": {
                "توافق @اسم1 @اسم2": "حساب نسبة التوافق بين شخصين",
                "توافقي مع @اسم_المستخدم": "حساب توافقك مع شخص آخر",
                "توافق عشوائي": "اختيار شخصين عشوائياً وحساب التوافق بينهما"
            },
            "💬 نظام الدردشة التفاعلية": {
                "مرحبا ليان": "التحية والترحيب مع البوتة ليان",
                "كيف حالك بوتة": "الاستفسار عن حال البوتة",
                "من مصممك ليان": "معرفة مطور البوتة ليان",
                "أي رسالة تحتوي على كلمة 'ليان' أو 'بوتة'": "ليان سترد عليها تلقائياً",
                "ليان + أي محادثة": "محادثة تفاعلية ذكية مع البوتة ليان",
                "بوتة + أي محادثة": "محادثة تفاعلية ذكية مع البوتة ليان"
            },
            "🧠 نظام الذكاء المحسن (للمصرح لهم فقط)": {
                "ذكاء تشغيل": "تفعيل نظام التعلم الذكي المحسن",
                "ذكاء ايقاف": "إيقاف نظام التعلم الذكي",
                "علم [معلومة]": "تعليم ليان معلومة جديدة لتتذكرها",
                "ذكاء تحديث": "تحديث وحفظ قاعدة المعرفة المحسنة",
                "ذكاء احصائيات": "عرض إحصائيات التعلم والذكاء"
            },
            "🧠 نظام الذكاء الاصطناعي المحلي": {
                "ذكاء حالة": "عرض حالة نظام الذكاء الاصطناعي المحلي",
                "ذكاء احصائياتي": "عرض إحصائياتك الشخصية مع البوت",
                "ذكاء احصائيات @المستخدم": "عرض إحصائيات مستخدم معين",
                "ذكاء تحليل": "تحليل شامل لجميع المستخدمين (للمديرين)",
                "أي محادثة مع البوت": "تعلم تلقائي من تفاعلاتك وتخصيص الردود",
                "تحليل المشاعر": "فهم مشاعرك والرد بما يناسبها",
                "ذاكرة المحادثات": "تذكر المحادثات السابقة وبناء عليها"
            },
            "🗣️ نظام الردود المخصصة (للمصرح لهم فقط)": {
                'اضف رد "تريجر" "رد" [فئة]': "إضافة رد مخصص جديد للبوتة",
                'احذف رد "تريجر"': "حذف جميع ردود تريجر معين",
                'احذف رد "تريجر" "رد_محدد"': "حذف رد محدد من تريجر معين",
                "عرض الردود": "عرض جميع التريجرز والردود المخصصة",
                'ردود فئة "اسم_الفئة"': "عرض ردود فئة معينة (تحية، مشاعر، طعام...)",
                "احصائيات الردود": "عرض إحصائيات شاملة للردود المخصصة",
                'صدر الردود ["اسم_الملف"]': "تصدير الردود لملف احتياطي",
                'استورد الردود "اسم_الملف"': "استيراد ردود من ملف خارجي",
                "الفئات المتاحة": "تحية، مشاعر، طعام، ألوان، عام",
                "ردود تلقائية": "البوتة ستستخدم الردود المخصصة تلقائياً"
            },
            "⚡ نظام التليبورت السريع (للمصرح لهم)": {
                "الضغط الثلاثي": "اضغط 3 مرات على نفس المكان للتليبورت إليه",
                "تليبورت تشغيل": "تفعيل نظام التليبورت الثلاثي",
                "تليبورت ايقاف": "إيقاف نظام التليبورت الثلاثي",
                "تليبورت حالة": "عرض حالة نظام التليبورت الحالية"
            },
            "💰 نظام الغولد (المحسن)": {
                "محفظة": "عرض رصيد البوت وحالة التخويل",
                "ارسل غولد @المستخدم [المبلغ]": "إرسال غولد (للمخولين فقط)",
                "المخولين": "عرض قائمة المستخدمين المخولين لإرسال الغولد",
                "اسمي [الاسم]": "حفظ اسمك الحقيقي في نظام التعلم",
                "ما هو اسمي": "الاستعلام عن اسمك المحفوظ عند ليان"
            },
            "👑 أوامر إدارة الغولد (cut_e فقط)": {
                "اضف مخول @المستخدم": "إضافة مستخدم مخول لإرسال الغولد",
                "حذف مخول @المستخدم": "حذف مستخدم من المخولين",
                "المخولين": "عرض جميع المستخدمين المخولين",
                "اسمي [الاسم]": "حفظ اسمك الحقيقي في نظام التعلم",
                "ما هو اسمي": "الاستعلام عن اسمك المحفوظ عند ليان"
            },
            "👑 نظام VIP التلقائي": {
                "إرسال 100+ غولد للبوت": "تفعيل عضوية VIP تلقائياً عند الدفع",
                "نظام تلقائي": "لا حاجة لأوامر، فقط ادفع 100 غولد أو أكثر",
                "تفعيل فوري": "العضوية تُفعل فور استلام الدفع"
            },
            "👑 نظام VIP والمراحل": {
                "شراء vip [مقدار_الغولد]": "شراء عضوية VIP بـ 100 غولد لمدة 30 يوم",
                "معلومات vip": "عرض معلومات عضويتك المميزة",
                "مستواي": "عرض مستواك وتقدمك في النظام",
                "مستوى @المستخدم": "عرض مستوى مستخدم آخر",
                "المتصدرين": "عرض لوحة أفضل 10 مستخدمين",
                "نظام تلقائي": "زيادة المستوى مع كل تفاعل ومحادثة"
            },
            "💰 نظام الغولد والتيبس (للمخولين فقط)": {
                "اضف مخول @المستخدم": "إضافة مستخدم لقائمة المخولين (للإدارة)",
                "حذف مخول @المستخدم": "حذف مستخدم من المخولين (للإدارة)",
                "قائمة المخولين": "عرض المستخدمين المخولين (للإدارة)",
                "ارسل تيبس [المقدار]": "إرسال تيبس لجميع المستخدمين في الغرفة",
                "احصائيات التيبس": "عرض إحصائيات شاملة للتيبس والإرساليات"
            },
            "⚔️ نظام القتال (للمصرح لهم فقط)": {
                "اقتلي @المستخدم": "بدء هجوم قتالي على المستخدم المحدد",
                "ليان اقتلي @المستخدم": "بديل لأمر الهجوم مع ذكر اسم ليان",
                "ايقاف الهجوم": "إيقاف الهجوم النشط حالياً",
                "نظام تلقائي": "تتبع وتجميد وهجوم مستمر حتى الإيقاف",
                "حركات قتالية": "استخدام حركات Fight وSlap وBoxing",
                "تأثير الإغماء": "الهدف يُصاب بالإغماء عند الهجوم"
            },
            "⚡ أوامر إدارية خاصة (1Sweetei1 فقط)": {
                "اضف vip @المستخدم [الأيام]": "إضافة عضوية VIP لأي مستخدم بدون دفع",
                "مستوى @المستخدم رقم": "تعديل مستوى أي مستخدم (1-10)",
                "عضوية دائمة": "@1Sweetei1 لديه عضوية VIP دائمة تلقائياً",
                "إدارة شاملة": "تحكم كامل في نظام VIP والمستويات"
            },
            "👗 أوامر تغيير الملابس (للمصرح لهم فقط)": {
                "equip @اسم_المستخدم": "نسخ ملابس مستخدم من الغرفة للبوت",
                "e @مستخدم1 @مستخدم2": "نسخ ملابس مستخدم2 للبوت ليتمكن مستخدم1 من نسخها",
                "q معرف_الآيتم": "إلباس البوت آيتم محدد باستخدام معرفه",
                "q": "إلباس البوت الساعة الافتراضية"
            },
            "🏠 نظام إدارة الغرف (للمصرح لهم فقط)": {
                "اضف روم \"اسم_الروم\" \"معرف_الروم\" \"رابط_الروم\"": "إضافة غرفة جديدة للنظام",
                "احذف روم \"اسم_الروم\"": "حذف غرفة من النظام",
                "اعرض روم \"اسم_الروم\"": "عرض معلومات الغرفة مع الرابط للانتقال",
                "انقلني لروم \"اسم_الروم\"": "نقل نفسك إلى غرفة محددة",
                "انقل @المستخدم لروم \"اسم_الروم\"": "نقل مستخدم آخر إلى غرفة محددة",
                "قائمة الغرف": "عرض جميع الغرف المتاحة",
                "معلومات روم \"اسم_الروم\"": "عرض تفاصيل غرفة معينة",
                "احصائيات الغرف": "عرض إحصائيات شاملة لنظام الغرف",
                "ابحث غرف \"النص\"": "البحث في أسماء الغرف",
                "عدل روم \"الاسم_القديم\" \"الاسم_الجديد\" \"الرابط_الجديد\"": "تعديل بيانات غرفة"
            },
            "⚙️ أوامر إدارة الأوامر الخارجية": {
                "تعديل امر \"اسم_الامر\" \"الخاصية\" \"القيمة\"": "تعديل إعدادات أمر (مثل: تفعيل، وصف)",
                "تفعيل امر \"اسم_الامر\"": "تفعيل أمر معين",
                "ايقاف امر \"اسم_الامر\"": "إيقاف أمر معين",
                "عرض اعدادات الاوامر": "عرض إعدادات جميع الأوامر",
                "اضف موقع \"اسم_الموقع\" X Y Z": "إضافة موقع تليبورت جديد",
                "حذف موقع \"اسم_الموقع\"": "حذف موقع تليبورت موجود",
                "صدر اعدادات [اسم_الملف]": "تصدير إعدادات الأوامر إلى ملف",
                "استورد اعدادات \"اسم_الملف\"": "استيراد إعدادات الأوامر من ملف"
            }
        }

    async def show_help_message(self):
        """عرض رسالة المساعدة بتنسيق جميل ومنظم"""
        commands_help = self.get_commands_help()

        await self.highrise.chat(self.format_bot_message("📋 ═══ دليل أوامر البوتة ليان ═══"))
        await asyncio.sleep(1)

        for category, commands in commands_help.items():
            await self.highrise.chat(self.format_bot_message(category))
            await asyncio.sleep(0.5)

            # تقسيم الأوامر إلى مجموعات صغيرة جداً لتجنب الرسائل الطويلة
            command_items = list(commands.items())
            for i in range(0, len(command_items), 2):  # تقليل عدد الأوامر في كل رسالة
                chunk = command_items[i:i+2]
                chunk_text = "\n".join([f"• {cmd[:25]}..." if len(cmd) > 25 else f"• {cmd}" for cmd, desc in chunk])
                await self.highrise.chat(self.format_bot_message(chunk_text))
                await asyncio.sleep(0.8)

        await self.highrise.chat(self.format_bot_message("💡 استخدموا الأوامر باللغة العربية"))
        await self.highrise.chat(self.format_bot_message("📞 للدعم: @1Sweetei1"))

    async def show_emotes_list(self):
        """عرض قائمة الحركات المتاحة"""
        try:
            help_text = get_emotes_help()

            # تقسيم النص إلى أجزاء لتجنب الرسائل الطويلة
            lines = help_text.split('\n')
            current_chunk = ""

            for line in lines:
                if len(current_chunk + line + '\n') > 200:  # حد الطول للرسالة
                    if current_chunk.strip():
                        await self.highrise.chat(self.format_bot_message(current_chunk.strip()))
                        await asyncio.sleep(0.8)
                    current_chunk = line + '\n'
                else:
                    current_chunk += line + '\n'

            # إرسال الجزء الأخير
            if current_chunk.strip():
                await self.highrise.chat(self.format_bot_message(current_chunk.strip()))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في عرض قائمة الحركات"))
            print(f"خطأ في عرض قائمة الحركات: {e}")

    async def on_chat(self, user: User, message: str) -> None:
        """معالج الرسائل المحسن مع ردود واضحة"""
        from chatbot_responses import contains_bot_keyword
        message_lower = message.lower().strip()

        # أمر المساعدة
        if message_lower in ["مساعدة", "الاوامر", "help", "commands"]:
            await self.show_help_message()
            return

        # أمر عرض قائمة الحركات
        if message_lower in ["emotes", "الحركات", "حركات متاحة", "عرض الحركات"]:
            await self.show_emotes_list()
            return

        # أمر مساعدة نظام الألوان
        elif message_lower == "اوامر الالوان":
            formatted_message = self.format_bot_message("🎨 ═══ أوامر نظام الألوان ═══")
            await self.highrise.chat(formatted_message)
            await asyncio.sleep(0.5)

            commands = [
                "📋 الأوامر المتاحة للجميع:",
                "• قائمة الألوان - عرض جميع الألوان المتاحة",
                "",
                "🔐 أوامر المستخدمين المصرح لهم:",
                "• لون [اسم_اللون] - تغيير لون الدردشة",
                "• اضف لون [اسم_اللون] [كود_اللون] - إضافة لون جديد",
                "• احذف لون [اسم_اللون] - حذف لون مخصص",
                "• ازالة لون - إعادة تعيين اللون للافتراضي",
                "",
                "💡 مثال على إضافة لون:",
                "اضف لون وردي #FFB6C1"
            ]

            for cmd in commands:
                if cmd:
                    formatted_message = self.format_bot_message(cmd)
                    await self.highrise.chat(formatted_message)
                    await asyncio.sleep(0.3)

        # أوامر إدارة نظام الألوان (للمستخدمين المصرح لهم و )
        if user.username == "0r4p" or (hasattr(self, 'gold_tip_system') and self.gold_tip_system.is_authorized(user.username)):

            # أمر إضافة لون جديد
            if message.startswith("اضف لون "):
                try:
                    parts = message.split(" ")
                    if len(parts) >= 3:
                        color_name = parts[2]
                        color_code = parts[3] if len(parts) > 3 else ""

                        if color_code:
                            result = color_system.add_color(color_name, color_code, user.username)
                            formatted_message = color_system.format_message(result["message"])
                            await self.highrise.chat(formatted_message)
                        else:
                            formatted_message = color_system.format_message("❌ تنسيق خاطئ! استخدم: اضف لون [اسم_اللون] [كود_اللون]")
                            await self.highrise.chat(formatted_message)
                    else:
                        formatted_message = color_system.format_message("❌ تنسيق خاطئ! استخدم: اضف لون [اسم_اللون] [كود_اللون]")
                        await self.highrise.chat(formatted_message)
                except Exception as e:
                    print(f"خطأ في أمر إضافة لون: {e}")

            # أمر تغيير لون الدردشة
            elif message.startswith("لون "):
                try:
                    color_name = message.replace("لون ", "").strip()
                    result = color_system.set_color(color_name, user.username)
                    formatted_message = color_system.format_message(result["message"])
                    await self.highrise.chat(formatted_message)
                except Exception as e:
                    print(f"خطأ في أمر تغيير اللون: {e}")

            # أمر إعادة تعيين اللون
            elif message == "ازالة لون" or message == "لون افتراضي":
                try:
                    result = color_system.reset_color(user.username)
                    # هنا لا نستخدم التنسيق لأننا نريد إظهار الرسالة بدون لون
                    await self.highrise.chat(result["message"])
                except Exception as e:
                    print(f"خطأ في أمر إعادة تعيين اللون: {e}")

            # أمر حذف لون
            elif message.startswith("احذف لون "):
                try:
                    color_name = message.replace("احذف لون ", "").strip()
                    result = color_system.remove_color(color_name)
                    formatted_message = color_system.format_message(result["message"])
                    await self.highrise.chat(formatted_message)
                except Exception as e:
                    print(f"خطأ في أمر حذف اللون: {e}")

        # أمر عرض قائمة الألوان (متاح للجميع)
        if message == "قائمة الألوان" or message == "الوان":
            try:
                if not color_system:
                    await self.highrise.chat(self.format_bot_message("❌ نظام الألوان غير متاح حالياً"))
                    return

                colors_info = color_system.get_colors_list()

                formatted_message = color_system.format_message("🎨 ═══ قائمة الألوان المتاحة ═══")
                await self.safe_chat(formatted_message)
                await asyncio.sleep(0.5)

                current_color_name = "لا يوجد"
                for color in colors_info["colors"]:
                    if color["is_current"]:
                        current_color_name = color["name"]

                    status = " (حالي) ✅" if color["is_current"] else ""
                    color_text = f"🎨 {color['name']}: {color['code']}{status}"
                    formatted_message = color_system.format_message(color_text)
                    await self.safe_chat(formatted_message)
                    await asyncio.sleep(0.3)

                summary = f"📊 المجموع: {colors_info['total_colors']} لون | اللون الحالي: {current_color_name}"
                formatted_message = color_system.format_message(summary)
                await self.safe_chat(formatted_message)

            except Exception as e:
                print(f"خطأ في عرض قائمة الألوان: {e}")
                try:
                    await self.safe_chat(self.format_bot_message("❌ حدث خطأ في عرض قائمة الألوان"))
                except:
                    pass

        # أوامر إدارة المستخدمين
        if user.username in self.special_users:
            if message_lower.startswith("اضف @"):
                await self.handle_add_user_command(user, message)
                return
            elif message_lower.startswith("حذف @"):
                await self.handle_remove_user_command(user, message)
                return
            elif message_lower == "عرض القائمة":
                await self.handle_show_user_list(user)
                return

        # أوامر تغيير الملابس (للمصرح لهم فقط)
        if message_lower.startswith("equip ") and await self.is_user_allowed(user):
            parts = message.split()
            if len(parts) < 2 or not parts[1].startswith("@"):
                await self.highrise.chat("❌ Usage: equip @username")
                return

            target_username = parts[1][1:]  # Remove @ symbol

            # البحث عن المستخدم في قاعدة البيانات أولاً
            try:
                if hasattr(self, 'webapi') and self.webapi:
                    user_info = await self.webapi.get_users(username=target_username, limit=1)
                    if not user_info.users:
                        await self.highrise.chat("❌ المستخدم غير موجود!")
                        return

                    target_user_id = user_info.users[0].user_id

                    # محاولة الحصول على ملابس المستخدم
                    target_outfit = await self.highrise.get_user_outfit(target_user_id)
                    if not target_outfit or not target_outfit.outfit:
                        await self.highrise.chat("❌ لا يمكن الحصول على ملابس هذا المستخدم!")
                        return

                    # تطبيق الملابس على البوت
                    await self.highrise.set_outfit(outfit=target_outfit.outfit)
                    await self.highrise.chat(self.format_bot_message(f"🎭 البوت ارتدى ملابس @{target_username}!"))
                else:
                    await self.highrise.chat("❌ خدمة WebAPI غير متاحة")

            except Exception as e:
                print(f"Error copying outfit: {e}")
                await self.highrise.chat("❌ حدث خطأ أثناء نسخ الملابس!")
            return

        if message_lower.startswith("e ") and await self.is_user_allowed(user):
            parts = message.split()
            if len(parts) == 3 and parts[1].startswith("@") and parts[2].startswith("@"):
                target1_username = parts[1][1:].strip()  # المستخدم الذي سينسخ الملابس
                target2_username = parts[2][1:].strip()  # المستخدم الذي ستُنسخ ملابسه

                try:
                    # البحث عن المستخدم الأول في النظام العالمي
                    user1_info = await self.webapi.get_users(username=target1_username, limit=1)
                    if not user1_info.users:
                        await self.highrise.chat(f"❌ المستخدم {target1_username} غير موجود في قاعدة البيانات العالمية!")
                        return

                    target1_user_id = user1_info.users[0].user_id

                    # البحث عن المستخدم الثاني في النظام العالمي
                    user2_info = await self.webapi.get_users(username=target2_username, limit=1)
                    if not user2_info.users:
                        await self.highrise.chat(f"❌ المستخدم {target2_username} غير موجود في قاعدة البيانات العالمية!")
                        return

                    target2_user_id = user2_info.users[0].user_id

                    # الحصول على ملابس المستخدم الثاني
                    target2_outfit = await self.highrise.get_user_outfit(target2_user_id)
                    if not target2_outfit or not target2_outfit.outfit:
                        await self.highrise.chat(f"❌ لا يمكن الحصول على ملابس {target2_username} من قاعدة البيانات!")
                        return

                    # البوت سيرتدي الملابس كوسيط
                    await self.highrise.set_outfit(outfit=target2_outfit.outfit)

                    await self.highrise.chat(self.format_bot_message(f"🎭 تم نسخ ملابس {target2_username} بنجاح!"))
                    await self.highrise.chat(self.format_bot_message(f"👤 {target1_username} يمكنه الآن نسخ الملابس من البوت"))

                except Exception as e:
                    print(f"Error in global outfit copying command: {e}")
                    await self.highrise.chat(f"❌ حدث خطأ أثناء نسخ الملابس من قاعدة البيانات العالمية")
            else:
                await self.highrise.chat("📝 الاستخدام: e @user1 @user2")
                await self.highrise.chat("🎯 user1 سينسخ ملابس user2 من أي مكان في النظام")
            return

        if message_lower.startswith("q "):
            # استخراج معرف الآيتم من الرسالة
            item_id = message.split("q ", 1)[1].strip()

            if not item_id:
                await self.highrise.chat("❌ اكتب q متبوعة بمعرف الآيتم")
                await self.highrise.chat("💡 مثال: q watch-n_room12019watch")
                return

            try:
                from highrise.models import Item, ItemType, Outfit

                # الحصول على الآيتمات الحالية
                current_outfit = await self.highrise.get_my_outfit()
                existing_items = list(current_outfit.outfit) if current_outfit and current_outfit.outfit else []

                # إنشاء الآيتم الجديد
                new_item = Item(
                    type=ItemType.clothing,
                    amount=1,
                    id=item_id
                )

                # إضافة الآيتم الجديد للآيتمات الموجودة
                existing_items.append(new_item)

                # إنشاء outfit جديد مع جميع الآيتمات
                new_outfit = Outfit(outfit=existing_items)

                # إلباس البوت الآيتم
                await self.highrise.set_outfit(outfit=new_outfit)
                await self.highrise.chat(self.format_bot_message(f"👕 تم إلباس البوت الآيتم {item_id} بنجاح! ✨"))

            except Exception as e:
                await self.highrise.chat(self.format_bot_message(f"✅ تم محاولة إلباس الآيتم: {item_id}"))
                await self.highrise.chat(self.format_bot_message("💡 إذا لم يظهر الآيتم، تأكد من صحة معرف الآيتم"))
            return

        # الأمر القديم q بدون معرف (للساعة)
        elif message_lower == "q":
            try:
                item_id = "watch-n_room12019watch"
                from highrise.models import Item, ItemType, Outfit

                current_outfit = await self.highrise.get_my_outfit()
                existing_items = list(current_outfit.outfit) if current_outfit and current_outfit.outfit else []

                watch_item = Item(
                    type=ItemType.clothing,
                    amount=1,
                    id=item_id
                )

                existing_items.append(watch_item)
                outfit = Outfit(outfit=existing_items)

                await self.highrise.set_outfit(outfit=outfit)
                await self.highrise.chat(self.format_bot_message(f"⌚ تم إلباس البوت الساعة الافتراضية بنجاح! ✨"))

            except Exception as e:
                await self.highrise.chat(self.format_bot_message("⌚ تم محاولة إلباس الساعة الافتراضية"))
            return


        # أمر إيقاف floss
        if message_lower == "stop floss" and await self.is_user_allowed(user):
            await self.stop_floss_loop()
            await self.highrise.chat(self.format_bot_message("✅ تم إيقاف رقصة floss بنجاح"))
            return

        # أمر إرسال القلوب للجميع
        if message_lower == "r" and user.username in self.haricler:
            await self.handle_hearts_all_command(user)
            return

        # أمر إرسال قلوب لمستخدم معين (محدود للـ user_list فقط)
        if message_lower.startswith("h @"):
            if await self.is_user_allowed_for_restricted_commands(user):
                # منع استخدام الأمر على cut_e
                target_username = message.split("@")[1].strip()
                if target_username.lower() == "1Sweetei1":
                    await self.highrise.chat(self.format_bot_message("⛔ لا يمكن استخدام هذا الأمر على صاحب البوت!"))
                    return
                await self.handle_hearts_user_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للأعضاء النشطين في البوت فقط"))
            return

        # أمر الاستراحة
        if message_lower == "rest":
            await self.highrise.send_emote("sit-idle-cute")
            await self.highrise.chat(self.format_bot_message(f"😌 @{user.username} يأخذ استراحة لطيفة!"))
            return

        # أمر الجلوس المستمر
        if message_lower == "ss":
            # إيقاف أي حركة سابقة تلقائياً
            if user.id in self.user_emote_loops:
                await self.stop_emote_loop(user.id)

            # بدء الجلوس المستمر
            self.user_emote_loops[user.id] = "single_emote"
            asyncio.create_task(self.continuous_single_emote(user.id, "sit-idle-cute"))
            return

        # أمر النكتة
        if message_lower in ["قل نكتة", "نكتة", "joke"]:
            await self.handle_joke_command(user)
            return

        # أمر السؤال
        if message_lower in ["اسألني", "سؤال", "question"]:
            await self.handle_question_command(user)
            return

        # أمر إيقاف السؤال
        if message_lower == "إيقاف السؤال" and await self.is_user_allowed(user):
            await self.handle_stop_question_command(user)
            return

        # أمر إرجاع البوتة لمكانها
        if message_lower == "ارجعي لمكانك ليان" or message_lower == "ارجعي مكانك بوتة":
            await self.handle_return_home_command(user)
            return

        # أمر العودة للموقع الأصلي (ليان روحي مكانك)
        if message_lower == "ليان روحي مكانك" or message_lower == "بوتة روحي مكانك":
            await self.handle_go_home_command(user)
            return

        # أمر فحص حالة البوت
        if message_lower in ["حالة البوت", "bot status", "حالة ليان"]:
            await self.handle_bot_status_command(user)
            return

        # أوامر إدارة نظام التليبورت الثلاثي
        if message_lower == "تليبورت تشغيل" and await self.is_user_allowed(user):
            await self.handle_enable_triple_click_teleport(user)
            return

        if message_lower == "تليبورت ايقاف" and await self.is_user_allowed(user):
            await self.handle_disable_triple_click_teleport(user)
            return

        if message_lower == "تليبورت حالة":
            await self.handle_teleport_status(user)
            return

        # أمر المحفظة
        if message_lower in ["محفظة", "المحفظة", "wallet", "balance", "الرصيد"]:
            await self.handle_wallet_command(user)
            return

        # أمر إرسال غولد (للمخولين فقط)
        if message_lower.startswith("ارسل غولد "):
            await self.handle_send_gold_command(user, message)
            return

        # أمر إضافة مستخدم مخول (1Sweetei1 فقط)
        if message_lower.startswith("اضف مخول ") and user.username == "1Sweetei1":
            await self.handle_add_authorized_user(user, message)
            return

        # أمر حذف مستخدم مخول (1Sweetei1 فقط)
        if message_lower.startswith("حذف مخول ") and user.username == "1Sweetei1":
            await self.handle_remove_authorized_user(user, message)
            return

        # أمر عرض المستخدمين المخولين
        if message_lower in ["المخولين", "قائمة المخولين", "المستخدمين المخولين"]:
            await self.handle_show_authorized_users(user)
            return

        # أمر حفظ الاسم الحقيقي - يتطلب ذكر اسم ليان
        if message_lower.startswith("ليان اسمي ") or message_lower.startswith("بوتة اسمي "):
            # استخراج الاسم بعد إزالة "ليان اسمي" أو "بوتة اسمي"
            if message_lower.startswith("ليان اسمي "):
                real_name = message[10:].strip()  # إزالة "ليان اسمي "
            else:
                real_name = message[10:].strip()  # إزالة "بوتة اسمي "
            await self.handle_save_real_name_with_name(user, real_name)
            return

        # أمر الاستعلام عن الاسم المحفوظ - يتطلب ذكر اسم ليان
        if any(phrase in message_lower for phrase in ["ليان ما هو اسمي", "ليان ما اسمي", "ليان اسمي ايش", "ليان شو اسمي", "ليان ايش اسمي", "بوتة ما هو اسمي", "بوتة ما اسمي", "بوتة اسمي ايش", "بوتة شو اسمي", "بوتة ايش اسمي"]):
            await self.handle_get_real_name(user)
            return

        # أوامر الذكاء الاصطناعي المحسن
        if message_lower == "ذكاء تشغيل" and await self.is_user_allowed(user):
            await self.handle_enable_ai_learning(user)
            return

        if message_lower == "ذكاء ايقاف" and await self.is_user_allowed(user):
            await self.handle_disable_ai_learning(user)
            return

        if message_lower.startswith("علم ") and await self.is_user_allowed(user):
            await self.handle_teach_ai(user, message)
            return

        if message_lower == "ذكاء تحديث" and await self.is_user_allowed(user):
            await self.handle_update_ai_knowledge(user)
            return

        # أوامر الذكاء الاصطناعي المحلي
        if message_lower == "ذكاء حالة":
            await self.handle_ai_status(user)
            return

        if message_lower.startswith("ذكاء احصائيات "):
            await self.handle_ai_user_stats(user, message)
            return

        if message_lower == "ذكاء احصائياتي":
            await self.handle_ai_my_stats(user)
            return

        if message_lower == "ذكاء تحليل" and await self.is_user_allowed(user):
            await self.handle_ai_analysis(user)
            return

        # أوامر نظام VIP والمراحل
        if message_lower.startswith("شراء vip ") and vip_system:
            await self.handle_buy_vip(user, message)
            return

        if message_lower == "معلومات vip" and vip_system:
            await self.handle_vip_info(user)
            return

        if message_lower == "مستواي" and vip_system:
            await self.handle_my_level(user)
            return

        if message_lower.startswith("مستوى @") and vip_system:
            await self.handle_user_level(user, message)
            return

        if message_lower == "المتصدرين" and vip_system:
            await self.handle_leaderboard(user)
            return



        # أوامر إدارة VIP والمستويات (cut_e فقط)
        if message_lower.startswith("اضف vip ") and user.username == "1Sweetei1" and vip_system:
            await self.handle_admin_add_vip(user, message)
            return

        if message_lower.startswith("مستوى ") and user.username == "1Sweetei1" and vip_system:
            await self.handle_admin_set_level(user, message)
            return

        # أوامر إدارة المشرفين (cut_e فقط)
        if message_lower.startswith("اضف مشرف ") and user.username == "1Sweetei1" and admin_system:
            await self.handle_add_admin_command(user, message)
            return

        if message_lower.startswith("حذف مشرف ") and user.username == "1Sweetei1" and admin_system:
            await self.handle_remove_admin_command(user, message)
            return

        if message_lower == "المشرفين" and admin_system:
            await self.handle_show_admins_command(user)
            return

        # أوامر الإعدادات (للمشرفين)
        if message_lower == "اعدادات" and self.is_admin_user(user):
            await self.handle_settings_command(user)
            return

        if message_lower.startswith("اعداد ") and self.is_admin_user(user):
            await self.handle_setting_update_command(user, message)
            return

        # أوامر إدارة الحركات (للمشرفين)
        if message_lower.startswith("اضف حركة ") and self.is_admin_user(user) and emote_manager:
            await self.handle_add_emote_command(user, message)
            return

        if message_lower.startswith("احذف حركة ") and self.is_admin_user(user) and emote_manager:
            await self.handle_remove_emote_command(user, message)
            return

        if message_lower.startswith("عدل حركة ") and self.is_admin_user(user) and emote_manager:
            await self.handle_edit_emote_command(user, message)
            return

        if message_lower == "الحركات المخصصة" and emote_manager:
            await self.handle_show_custom_emotes_command(user)
            return

        # أوامر إدارة الغرف (للمصرح لهم فقط)
        if message_lower.startswith("اضف روم ") and await self.is_user_allowed(user) and room_system:
            await self.handle_add_room_command(user, message)
            return

        if message_lower.startswith("احذف روم ") and await self.is_user_allowed(user) and room_system:
            await self.handle_remove_room_command(user, message)
            return

        if message_lower.startswith("اعرض روم ") and await self.is_user_allowed(user) and room_system:
            await self.handle_show_room_command(user, message)
            return

        if message_lower.startswith("انقل ") and await self.is_user_allowed(user) and room_system:
            await self.handle_transfer_user_command(user, message)
            return

        if message_lower == "قائمة الغرف" and room_system:
            await self.handle_show_rooms_command(user)
            return

        if message_lower.startswith("معلومات روم ") and room_system:
            await self.handle_room_info_command(user, message)
            return

        if message_lower == "احصائيات الغرف" and await self.is_user_allowed(user) and room_system:
            await self.handle_room_stats_command(user)
            return

        if message_lower.startswith("ابحث غرف ") and room_system:
            await self.handle_search_rooms_command(user, message)
            return

        if message_lower.startswith("عدل روم ") and await self.is_user_allowed(user) and room_system:
            await self.handle_edit_room_command(user, message)
            return

        # أوامر إدارة الردود المخصصة
        if message_lower.startswith("اضف رد ") and await self.is_user_allowed(user):
            await self.handle_add_custom_response(user, message)
            return

        if message_lower.startswith("احذف رد ") and await self.is_user_allowed(user):
            await self.handle_remove_custom_response(user, message)
            return

        if message_lower == "عرض الردود" and await self.is_user_allowed(user):
            await self.handle_show_custom_responses(user)
            return

        if message_lower.startswith("ردود فئة ") and await self.is_user_allowed(user):
            await self.handle_show_category_responses(user, message)
            return

        if message_lower == "احصائيات الردود" and await self.is_user_allowed(user):
            await self.handle_response_stats(user)
            return

        if message_lower.startswith("صدر الردود") and await self.is_user_allowed(user):
            await self.handle_export_responses(user, message)
            return

        if message_lower.startswith("استورد الردود") and await self.is_user_allowed(user):
            await self.handle_import_responses(user, message)
            return

        # أوامر التوافق
        if message_lower.startswith("توافق @") and message_lower.count("@") == 2:
            await self.handle_compatibility_command(user, message)
            return

        if message_lower.startswith("توافقي مع @"):
            await self.handle_my_compatibility_command(user, message)
            return

        if message_lower == "توافق عشوائي":
            await self.handle_random_compatibility_command(user)
            return

        # أمر معلومات المستخدم
        if message_lower.startswith("ik @"):
            await self.handle_user_info_command(user, message)
            return

        # أمر السحر (التحريك النفسي) - محدود للـ user_list فقط
        if message_lower.startswith("اسحر @"):
            if await self.is_user_allowed_for_restricted_commands(user):
                # منع استخدام الأمر على 1Sweetei1
                target_username = message.split("@")[1].strip()
                if target_username.lower() == "1Sweetei1":
                    await self.highrise.chat(self.format_bot_message("⛔ لا يمكن استخدام هذا الأمر على صاحب البوت!"))
                    return
                await self.handle_telekinesis_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للأعضاء النشطين في البوت فقط"))
            return

        # أمر تسس (حركة dotheworm) - محدود للـ user_list فقط
        if message_lower.startswith("تسس @"):
            if await self.is_user_allowed_for_restricted_commands(user):
                # منع استخدام الأمر على 1Sweetei1
                target_username = message.split("@")[1].strip()
                if target_username.lower() == "1Sweetei1":
                    await self.highrise.chat(self.format_bot_message("⛔ لا يمكن استخدام هذا الأمر على صاحب البوت!"))
                    return
                await self.handle_tess_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للأعضاء النشطين في البوت فقط"))
            return

        # أمر بوكس (ملاكمة) - محدود للـ user_list فقط
        if message_lower.startswith("بوكس @"):
            if await self.is_user_allowed_for_restricted_commands(user):
                # منع استخدام الأمر على 1Sweetei1
                target_username = message.split("@")[1].strip()
                if target_username.lower() == "1Sweetei1":
                    await self.highrise.chat(self.format_bot_message("⛔ لا يمكن استخدام هذا الأمر على صاحب البوت!"))
                    return
                await self.handle_boxing_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للأعضاء النشطين في البوت فقط"))
            return

        # أمر نظام القتل (للمصرح لهم فقط)
        if message_lower.startswith("اقتلي @") or message_lower.startswith("ليان اقتلي @"):
            if await self.is_user_allowed(user):
                await self.handle_attack_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للمصرح لهم فقط"))
            return

        # أمر إيقاف الهجوم
        if message_lower == "ايقاف الهجوم" and await self.is_user_allowed(user):
            await self.handle_stop_attack_command(user)
            return

        # أوامر خاصة بـ 1Sweetei1 للتتبع
        if user.username == "1Sweetei1":
            if message_lower.startswith("تتبعي @"):
                await self.handle_follow_user_command(user, message)
                return
            elif message_lower == "ايقاف التتبع":
                await self.handle_stop_following_command(user)
                return
            elif message_lower == "الحقني":
                await self.handle_follow_cut_e_command(user)
                return
            # أمر توقفي - متاح لجميع المصرح لهم
        if message_lower == "توقفي" and await self.is_user_allowed(user):
            await self.handle_stop_following_command(user)
            return

        # أوامر خاصة بـ 1Sweetei1 للتتبع
        if user.username == "1Sweetei1":
            if message_lower.startswith("تتبعي @"):
                await self.handle_follow_user_command(user, message)
                return
            elif message_lower == "ايقاف التتبع":
                await self.handle_stop_following_command(user)
                return
            elif message_lower == "الحقني":
                await self.handle_follow_cut_e_command(user)
                return
            elif message_lower.startswith("هاااات @"):
                # معالجة خاصة فورية لأمر هات من 1Sweetei1
                try:
                    target_username = message.split("@")[1].strip()
                    await self.teleport_user_next_to(target_username, user)
                except IndexError:
                    await self.highrise.chat("❌ تنسيق خاطئ! استخدم: هات @اسم_المستخدم")
                return

        # أمر بدء الأرجحة - محدود للـ user_list فقط
        if message_lower.startswith("ارجح @"):
            if await self.is_user_allowed_for_restricted_commands(user):
                # منع استخدام الأمر على 1Sweetei1
                target_username = message.split("@")[1].strip()
                if target_username.lower() == "1Sweetei1":
                    await self.highrise.chat(self.format_bot_message("⛔ لا يمكن استخدام هذا الأمر على صاحب البوت!"))
                    return
                await self.handle_infinite_swing_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للأعضاء النشطين في البوت فقط"))
            return

        # أمر إيقاف الأرجحة
        if message_lower.startswith("وقف ارجحة @") and await self.is_user_allowed(user):
            await self.handle_stop_swing_command(user, message)
            return

        # أمر تعليق المستخدم (ثبت)
        if message_lower.startswith("علق @") and await self.is_user_allowed(user):
            await self.handle_freeze_user_command(user, message)
            return

        # أمر تحرير المستخدم (حرر)
        if message_lower.startswith("حرر @") and await self.is_user_allowed(user):
            await self.handle_unfreeze_user_command(user, message)
            return

        # أوامر النقل المختلفة
        teleport_locations = {
            "واااسط": Position(7, 5.5, 15),
            "فلاوق": Position(10, 15.25, 7),
            "تحااتت": Position(2, 0, 13),
            "kتت2": Position(10.5, 12.9, 3.5),
        }

        if message_lower in teleport_locations:
            await self.handle_teleport_location(user, message_lower, teleport_locations[message_lower])
            return

        # فحص إذا كان هناك سؤال نشط والرسالة قد تكون إجابة
        if self.question_active and not message_lower.startswith(('مساعدة', 'الاوامر', 'help', 'commands', 'emotes', 'الحركات')) and not any(keyword in message_lower for keyword in ['ليان', 'بوتة', 'bot']):
            await self.check_user_answer(user, message)
            return

        # فحص أوامر التتبع قبل الردود العادية - يجب ذكر اسم ليان
        from chatbot_responses import check_follow_command, get_busy_rejection, contains_bot_keyword
        
        # التحقق من أن الرسالة تحتوي على اسم ليان أو بوتة
        if contains_bot_keyword(message):
            follow_command_response = check_follow_command(message)
            if follow_command_response:
                # التحقق من صلاحيات المستخدم للتتبع
                if user.username == "1Sweetei1" or user.username in self.special_users or user.username in self.user_list:
                    # فحص إذا كان البوت يتبع شخص آخر بالفعل
                    if self.following_task and self.following_username and self.following_username != user.username:
                        await self.highrise.chat(self.format_bot_message(f"😅 أنا أتبع @{self.following_username} حالياً! انتظر حتى أنتهي ❤️"))
                        return

                    # تنفيذ أمر التتبع
                    await self.highrise.chat(follow_command_response)

                    # بدء التتبع حسب نوع المستخدم
                    if user.username == "cut_e":
                        # أمر "ليان الحقني" خاص بـ 1Sweetei1
                        if self.following_task:
                            self.following_task.cancel()
                        self.following_username = "1Sweetei1"
                        self.following_task = asyncio.create_task(self.follow_cut_e())
                    else:
                        # تتبع عادي للمستخدمين المميزين مع ذكر اسم ليان
                        if self.following_task:
                            self.following_task.cancel()
                        self.following_username = user.username
                        self.following_task = asyncio.create_task(self.follow_user(user))

                else:
                    # رد رفض مزاحي للمستخدمين غير المخولين مع توضيح
                    rejection_response = get_busy_rejection()
                    await self.highrise.chat(rejection_response)
                    await self.highrise.chat(self.format_bot_message("💡 للحصول على صلاحيات، تواصل مع @1Sweetei1"))
                return

        # نظام الردود التلقائية للمحادثة
        chatbot_response = get_chatbot_response(message, user.username)

        # تحديث مستوى المستخدم عند التفاعل
        from chatbot_responses import contains_bot_keyword
        if vip_system and (contains_bot_keyword(message) or chatbot_response):
            level_result = vip_system.add_interaction(user.username)
            if level_result.get("level_up"):
                # إرسال رسالة ترقية بعد الرد
                asyncio.create_task(self.announce_level_up(user.username, level_result))
        if chatbot_response:
            # إذا كان الرد متعلق بأمر زواج من 1Sweetei1، تبدأ في تتبع المستخدم المذكور
            if user.username == "1Sweetei1" and "سأتزوج" in chatbot_response and "@" in chatbot_response:
                target_username = chatbot_response.split("@")[1].split()[0]
                await self.send_long_message(chatbot_response)
                await asyncio.sleep(1)
                # بدء تتبع المستخدم الجديد
                try:
                    room_users = await self.highrise.get_room_users()
                    target_user = next((u for u, _ in room_users.content if u.username.lower() == target_username.lower()), None)
                    if target_user:
                        if self.following_task:
                            self.following_task.cancel()
                        self.following_username = target_username
                        self.following_task = asyncio.create_task(self.follow_user(target_user))
                        await self.highrise.chat(self.format_bot_message(f"💍 @{target_username} أنا زوجتك من اليوم بأمر من صانعي! ❤️"))
                except:
                    pass
            else:
                # إذا كان رد بوسة من 1Sweetei1، تنفذ حركة kiss
                if user.username == "1Sweetei1" and ("مححححح" in chatbot_response or "💋" in chatbot_response):
                    await self.send_long_message(chatbot_response)
                    try:
                        await self.highrise.send_emote("emote-kiss", user.id)
                    except:
                        pass
                else:
                    await self.send_long_message(chatbot_response)
            return

        # فقط إذا ذُكر اسم ليان في الرسالة
        if self.ai_learning_mode and ai_brain and contains_bot_keyword(message):
            try:
                # تعلم من التفاعل عند ذكر اسم ليان فقط
                ai_brain.learn_from_interaction(user.username, message)
                ai_brain.save_conversation(user.username, message)

                # محاولة توليد رد ذكي فقط إذا ذُكر اسم ليان
                smart_response = ai_brain.generate_smart_response(user.username, message)
                if smart_response:
                    await self.send_long_message(smart_response)
                    return
            except Exception as e:
                print(f"خطأ في الذكاء المحلي: {e}")

        # باقي الأوامر...
        await self.handle_other_commands(user, message)

    async def handle_add_user_command(self, user: User, message: str):
        """معالج أمر إضافة مستخدم"""
        try:
            target_username = message.split("@")[1].strip()
            if target_username not in self.user_list:
                self.user_list.append(target_username)
                self.save_user_list()
                await self.highrise.chat(self.format_bot_message(f"✅ تم إضافة @{target_username} إلى قائمة المصرح لهم بنجاح!"))
            else:
                await self.highrise.chat(self.format_bot_message(f"⚠️ @{target_username} موجود بالفعل في القائمة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: اضف @اسم_المستخدم"))

    async def handle_remove_user_command(self, user: User, message: str):
        """معالج أمر حذف مستخدم"""
        try:
            target_username = message.split("@")[1].strip()
            if target_username in self.user_list:
                self.user_list.remove(target_username)
                self.save_user_list()
                await self.highrise.chat(self.format_bot_message(f"✅ تم حذف @{target_username} من القائمة بنجاح!"))
            else:
                await self.highrise.chat(self.format_bot_message(f"⚠️ @{target_username} غير موجود في القائمة أصلاً"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: حذف @اسم_المستخدم"))

    async def handle_show_user_list(self, user: User):
        """معالج أمر عرض قائمة المستخدمين"""
        if self.user_list:
            await self.highrise.chat(self.format_bot_message("📋 قائمة المستخدمين المصرح لهم:"))
            for i in range(0, len(self.user_list), 5):
                chunk = self.user_list[i:i+5]
                numbered_chunk = [f"{i+j+1}. @{username}" for j, username in enumerate(chunk)]
                await self.highrise.chat(self.format_bot_message("\n".join(numbered_chunk)))
                await asyncio.sleep(0.5)
        else:
            await self.highrise.chat(self.format_bot_message("📝 القائمة فارغة حالياً"))



    async def handle_hearts_all_command(self, user: User):
        """معالج أمر إرسال القلوب للجميع"""
        try:
            room_users = await self.highrise.get_room_users()
            sent_count = 0

            for u_obj, pos in room_users.content:
                try:
                    await self.highrise.react("heart", u_obj.id)
                    sent_count += 1
                    await asyncio.sleep(0.1)
                except:
                    continue

            await self.highrise.chat(self.format_bot_message(f"💖 تم إرسال القلوب لـ {sent_count} مستخدم بواسطة @{user.username}!"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في إرسال القلوب"))

    async def handle_hearts_user_command(self, user: User, message: str):
        """معالج أمر إرسال قلوب لمستخدم معين"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            target_found = False

            for u_obj, pos in room_users.content:
                if u_obj.username.lower() == target_username.lower():
                    for _ in range(20):
                        try:
                            await self.highrise.react("heart", u_obj.id)
                            await asyncio.sleep(0.05)
                        except:
                            continue
                    target_found = True
                    await self.highrise.chat(self.format_bot_message(f"💕 تم إرسال 20 قلب لـ @{target_username}!"))
                    break

            if not target_found:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: h @اسم_المستخدم"))

    async def handle_telekinesis_command(self, user: User, message: str):
        """معالج أمر السحر (التحريك النفسي)"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            target_found = False

            for u_obj, pos in room_users.content:
                if u_obj.username.lower() == target_username.lower():
                    try:
                        # تنفيذ حركة السحر على الساحر
                        await self.highrise.send_emote("emote-pose7", user.id)
                        await self.highrise.chat(self.format_bot_message(f"🧙‍♂️ @{user.username} يستخدم السحر على @{target_username}! ✨🔮"))

                        # بدء التحريك النفسي للضحية
                        asyncio.create_task(self.telekinesis_effect(u_obj))
                        target_found = True
                        break
                    except Exception as e:
                        await self.highrise.chat(self.format_bot_message(f"❌ فشل في استخدام السحر على @{target_username}"))
                        print(f"خطأ في السحر: {e}")
                        return

            if not target_found:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: اسحر @اسم_المستخدم"))

    async def telekinesis_effect(self, target_user: User) -> None:
        """تأثير التحريك النفسي - رفع الضحية في الهواء لمدة 20 ثانية"""
        try:
            # الحصول على الموقع الحالي للضحية
            room_users = await self.highrise.get_room_users()
            original_position = None

            for u_obj, pos in room_users.content:
                if u_obj.id == target_user.id:
                    original_position = pos
                    break

            if not original_position:
                return

            await self.highrise.chat(self.format_bot_message(f"✨ @{target_user.username} يرتفع في الهواء بقوة السحر! 🌟"))

            # رفع الضحية في الهواء وتحريكها لمدة 20 ثانية
            start_time = time.time()
            floating_height = original_position.y + 8.0  # رفع 8 وحدات في الهواء

            while time.time() - start_time < 20:  # 20 ثانية
                try:
                    # تحريك الضحية في الهواء بحركة دائرية
                    current_time = time.time() - start_time

                    # حساب الموقع الجديد بحركة دائرية
                    radius = 3.0
                    angle = current_time * 0.5  # سرعة الدوران

                    new_x = original_position.x + radius * math.cos(angle)
                    new_z = original_position.z + radius * math.sin(angle)

                    # تغيير الارتفاع قليلاً للحركة العمودية
                    height_variation = 2.0 * math.sin(current_time * 2)
                    new_y = floating_height + height_variation

                    floating_position = Position(new_x, new_y, new_z, original_position.facing)
                    await self.highrise.teleport(target_user.id, floating_position)

                    # تنفيذ حركات مختلفة أثناء التحليق
                    if int(current_time) % 4 == 0:
                        await self.highrise.send_emote("emote-float", target_user.id)
                    elif int(current_time) % 4 == 2:
                        await self.highrise.send_emote("emote-gravity", target_user.id)

                    await asyncio.sleep(0.5)  # تحديث كل نصف ثانية

                except Exception as e:
                    print(f"خطأ في تأثير السحر: {e}")
                    break

            # إعادة الضحية إلى الأرض
            landing_position = Position(original_position.x, original_position.y, original_position.z, original_position.facing)
            await self.highrise.teleport(target_user.id, landing_position)
            await self.highrise.send_emote("emote-dizzy", target_user.id)
            await self.highrise.chat(self.format_bot_message(f"💫 @{target_user.username} عاد إلى الأرض! السحر انتهى ✨"))

        except Exception as e:
            print(f"خطأ في التحريك النفسي: {e}")
            # في حالة الخطأ، أعد الضحية لموقعها الأصلي
            if original_position:
                try:
                    await self.highrise.teleport(target_user.id, original_position)
                except:
                    pass

    async def handle_tess_command(self, user: User, message: str):
        """معالج أمر تسس (حركة dotheworm)"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            target_found = False

            for u_obj, pos in room_users.content:
                if u_obj.username.lower() == target_username.lower():
                    try:
                        await self.highrise.send_emote("emote-snake", u_obj.id)
                        await self.highrise.chat(self.format_bot_message(f"🐍 @{user.username} افعى @{target_username}! تسسسس 🐍"))
                        target_found = True
                        break
                    except Exception as e:
                        await self.highrise.chat(self.format_bot_message(f"❌ فشل في تنفيذ الحركة على @{target_username}"))
                        print(f"خطأ في حركة تسس: {e}")
                        return

            if not target_found:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: تسس @اسم_المستخدم"))

    async def handle_boxing_command(self, user: User, message: str):
        """معالج أمر بوكس (ملاكمة)"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            target_found = False

            for u_obj, pos in room_users.content:
                if u_obj.username.lower() == target_username.lower():
                    try:
                        # تنفيذ حركة SuperPunch على المستخدم الطالب
                        await self.highrise.send_emote("emote-superpunch", user.id)

                        # تنفيذ حركة Stunned على المستهدف مرتين
                        await self.highrise.send_emote("emoji-dizzy", u_obj.id)
                        await asyncio.sleep(4.1)  # انتظار اكتمال الحركة الأولى
                        await self.highrise.send_emote("emoji-dizzy", u_obj.id)

                        await self.highrise.chat(self.format_bot_message(f"🥊 @{user.username} لكم @{target_username} بقوة! KO! 💫🥴"))
                        target_found = True
                        break
                    except Exception as e:
                        await self.highrise.chat(self.format_bot_message(f"❌ فشل في تنفيذ الملاكمة على @{target_username}"))
                        print(f"خطأ في حركة بوكس: {e}")
                        return

            if not target_found:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: بوكس @اسم_المستخدم"))

    async def handle_joke_command(self, user: User):
        """معالج أمر النكتة"""
        try:
            # الحصول على نكتة عشوائية
            joke = get_random_joke()
            funny_response = get_funny_response()

            # إرسال النكتة
            await self.highrise.chat(self.format_bot_message(f"🎭 نكتة لـ @{user.username}:"))
            await asyncio.sleep(1)
            await self.highrise.chat(self.format_bot_message(joke))
            await asyncio.sleep(2)
            await self.highrise.chat(self.format_bot_message(funny_response))

            # إرسال إيموت مضحك
            try:
                laugh_emotes = ["emote-laughing2", "emoji-clapping", "emote-happy"]
                selected_emote = random.choice(laugh_emotes)
                await self.highrise.send_emote(selected_emote, user.id)
            except Exception as emote_error:
                print(f"خطأ في إرسال إيموت الضحك: {emote_error}")

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في سرد النكتة"))
            print(f"خطأ في أمر النكتة: {e}")

    async def handle_follow_user_command(self, user: User, message: str):
        """معالج أمر تتبع مستخدم (1Sweetei1 فقط)"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            target_user = next((u for u, _ in room_users.content if u.username.lower() == target_username.lower()), None)

            if target_user:
                if self.following_task:
                    self.following_task.cancel()

                self.following_username = target_username
                self.following_task = asyncio.create_task(self.follow_user(target_user))
                await self.highrise.chat(self.format_bot_message(f"👀 بدأت في تتبع @{target_username} بأمر من 1Sweetei1"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: تتبع @اسم_المستخدم"))

    async def handle_stop_following_command(self, user: User):
        """معالج أمر إيقاف التتبع"""
        if self.following_task:
            self.following_task.cancel()
            self.following_task = None
            await self.highrise.chat(self.format_bot_message(f"✋ تم إيقاف تتبع @{self.following_username}"))
            self.following_username = None
        else:
            await self.highrise.chat(self.format_bot_message("ℹ️ لا يتم تتبع أي مستخدم حالياً"))

    async def handle_follow_cut_e_command(self, user: User):
        """معالج أمر الحقيني (تتبع 1Sweetei1)"""
        if self.following_task:
            self.following_task.cancel()

        self.following_username = "1Sweetei1"
        self.following_task = asyncio.create_task(self.follow_cut_e())
        await self.highrise.chat(self.format_bot_message("🚶‍♀️ بدأت في تتبعك يا 1Sweetei1! سأكون خلفك دائماً 👀"))

    async def handle_stop_following_cut_e_command(self, user: User):
        """معالج أمر توقف (إيقاف تتبع 1Sweetei1)"""
        if self.following_task:
            self.following_task.cancel()
            self.following_task = None
            await self.highrise.chat(self.format_bot_message("✋ توقفت عن التتبع بأمر من 1Sweetei1"))
            self.following_username = None
        else:
            await self.highrise.chat(self.format_bot_message("ℹ️ لست أتتبع أحداً حالياً"))

    async def handle_infinite_swing_command(self, user: User, message: str):
        """معالج أمر الأرجحة اللانهائية"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            user_info = next((info for info in room_users.content if info[0].username.lower() == target_username.lower()), None)

            if user_info:
                target_user_obj = user_info[0]
                if target_user_obj.id in self.swing_tasks:
                    await self.highrise.chat(self.format_bot_message(f"⚠️ @{target_username} يتم أرجحته بالفعل!"))
                    return

                swing_task = asyncio.create_task(self.infinite_swing(target_user_obj))
                self.swing_tasks[target_user_obj.id] = swing_task
                await self.highrise.chat(self.format_bot_message(f"🎢 بدأت الأرجحة لـ @{target_username} - استمتع بالرحلة!"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: ارجح @اسم_المستخدم"))

    async def handle_stop_swing_command(self, user: User, message: str):
        """معالج أمر إيقاف الأرجحة"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            target_user = next((u for u, _ in room_users.content if u.username.lower() == target_username.lower()), None)

            if target_user and target_user.id in self.swing_tasks:
                self.swing_tasks[target_user.id].cancel()
                del self.swing_tasks[target_user.id]
                await self.highrise.chat(self.format_bot_message(f"⏹️ تم إيقاف الأرجحة لـ @{target_username}"))
            else:
                await self.highrise.chat(self.format_bot_message(f"ℹ️ @{target_username} ليس في حالة أرجحة حالياً"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: وقف ارجحة @اسم_المستخدم"))

    async def handle_freeze_user_command(self, user: User, message: str):
        """معالج أمر تعليق المستخدم (ثبت)"""
        try:
            target_username = message.split("@")[1].strip()

            # التحقق من أن المستخدم ليس في قائمة الاستثناءات
            if target_username.lower() in [h.lower() for h in self.haricler]:
                await self.highrise.chat(self.format_bot_message(f"⛔ @{target_username} موجود في قائمة الاستثناءات ولا يمكن تعليقه."))
                return

            room_users = await self.highrise.get_room_users()
            target_user_obj = next((u for u, _ in room_users.content if u.username.lower() == target_username.lower()), None)

            if target_user_obj:
                # إذا كان المستخدم معلق بالفعل، إيقاف التعليق السابق أولاً
                if target_user_obj.id in self.position_tasks:
                    tasks = self.position_tasks.pop(target_user_obj.id, [])
                    for task in tasks:
                        task.cancel()

                # الحصول على الموقع الحالي للمستخدم
                current_position = next((pos for u, pos in room_users.content if u.id == target_user_obj.id), None)

                if current_position:
                    # بدء مراقبة الموقع
                    freeze_task = asyncio.create_task(self.freeze_user_position(target_user_obj, current_position))

                    if target_user_obj.id not in self.position_tasks:
                        self.position_tasks[target_user_obj.id] = []
                    self.position_tasks[target_user_obj.id].append(freeze_task)

                    await self.highrise.chat(self.format_bot_message(f"🔒 تم تعليق @{target_username} في موقعه الحالي!"))
                else:
                    await self.highrise.chat(self.format_bot_message(f"❌ لم يتم العثور على موقع @{target_username}"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: علق @اسم_المستخدم"))

    async def handle_unfreeze_user_command(self, user: User, message: str):
        """معالج أمر تحرير المستخدم (حرر)"""
        try:
            target_username = message.split("@")[1].strip()
            room_users = await self.highrise.get_room_users()
            target_user_obj = next((u for u, _ in room_users.content if u.username.lower() == target_username.lower()), None)

            if target_user_obj:
                if target_user_obj.id in self.position_tasks:
                    tasks = self.position_tasks.pop(target_user_obj.id, [])
                    for task in tasks:
                        task.cancel()
                    await self.highrise.chat(self.format_bot_message(f"🔓 تم تحرير @{target_username}! يمكنه الآن الحركة بحرية"))
                else:
                    await self.highrise.chat(self.format_bot_message(f"ℹ️ @{target_username} ليس معلقاً حالياً"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: حرر @اسم_المستخدم"))

    async def handle_teleport_location(self, user: User, location_name: str, position: Position):
        """معالج أوامر النقل للمواقع المختلفة"""
        try:
            await self.teleport(user, position)
            location_names_ar = {
                "وسط": "الوسط",
                "فوق": "الأعلى",
                "تحت": "الأسفل",
                "k2": "الموقع الخاص K2"
            }
            await self.highrise.chat(self.format_bot_message(f"📍 تم نقل @{user.username} إلى {location_names_ar.get(location_name, location_name)}"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message(f"❌ فشل في النقل إلى {location_name}"))
            print(f"خطأ في النقل: {e}")

    async def handle_wallet_command(self, user: User):
        """معالج أمر المحفظة - يعرض الرصيد الحقيقي من Highrise"""
        try:
            # الحصول على الرصيد الحقيقي من Highrise
            wallet_info = await self.highrise.get_wallet()

            await self.highrise.chat(self.format_bot_message("💰 ═══ محفظة البوت ═══"))
            await self.highrise.chat(self.format_bot_message(f"🏆 الغولد المتاح: {wallet_info.content[0].amount}"))

            # عرض حالة التخويل للمستخدم
            if gold_tip_system and gold_tip_system.is_authorized(user.username):
                await self.highrise.chat(self.format_bot_message(f"✅ @{user.username} مخول لإرسال الغولد"))
                await self.highrise.chat(self.format_bot_message("💡 استخدم: ارسل غولد @المستخدم [المبلغ]"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ @{user.username} غير مخول لإرسال الغولد"))
                await self.highrise.chat(self.format_bot_message("💡 تواصل مع @1Sweetei1 للحصول على التخويل"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض محفظة البوت"))
            print(f"خطأ في أمر المحفظة: {e}")

    async def handle_send_gold_command(self, user: User, message: str):
        """معالج أمر إرسال الغولد (للمخولين فقط)"""
        try:
            # فحص التخويل
            if not gold_tip_system or not gold_tip_system.is_authorized(user.username):
                await self.highrise.chat(self.format_bot_message("❌ ليس لديك صلاحية إرسال الغولد"))
                await self.highrise.chat(self.format_bot_message("💡 تواصل مع @1Sweetei1 للحصول على التخويل"))
                return

            # تحليل الأمر: ارسل غولد @المستخدم المبلغ
            parts = message.split()
            if len(parts) != 4:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message("📝 الاستخدام: ارسل غولد @المستخدم [المبلغ]"))
                await self.highrise.chat(self.format_bot_message("💡 مثال: ارسل غولد @john 50"))
                return

            target_username = parts[2].replace("@", "")

            try:
                amount = int(parts[3])
                if amount <= 0:
                    await self.highrise.chat(self.format_bot_message("❌ المبلغ يجب أن يكون أكبر من صفر"))
                    return
            except ValueError:
                await self.highrise.chat(self.format_bot_message("❌ المبلغ يجب أن يكون رقم صحيح"))
                return

            # التحقق من الرصيد
            wallet_info = await self.highrise.get_wallet()
            current_gold = wallet_info.content[0].amount

            if current_gold < amount:
                await self.highrise.chat(self.format_bot_message(f"❌ رصيد البوت غير كافي!"))
                await self.highrise.chat(self.format_bot_message(f"💰 الرصيد الحالي: {current_gold} غولد"))
                await self.highrise.chat(self.format_bot_message(f"🎯 المطلوب: {amount} غولد"))
                return

            # البحث عن المستخدم في الغرفة
            room_users = await self.highrise.get_room_users()
            target_user = next((u for u, _ in room_users.content
                              if u.username.lower() == target_username.lower()), None)

            if not target_user:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
                return

            # إرسال الغولد
            try:
                # تحديد نوع الغولد المناسب
                gold_item = self.get_best_gold_item(amount)
                await self.highrise.tip_user(target_user.id, gold_item)

                await self.highrise.chat(self.format_bot_message(f"✅ تم إرسال {amount} غولد بنجاح!"))
                await self.highrise.chat(self.format_bot_message(f"🎁 من @{user.username} إلى @{target_username}"))
                await self.highrise.chat(self.format_bot_message(f"💝 بحب وتقدير!"))

                # عرض الرصيد المحدث
                try:
                    updated_wallet = await self.highrise.get_wallet()
                    new_balance = updated_wallet.content[0].amount
                    await self.highrise.chat(self.format_bot_message(f"📊 الرصيد المتبقي: {new_balance} غولد"))
                except:
                    pass

            except Exception as tip_error:
                print(f"خطأ في إرسال الغولد: {tip_error}")
                await self.highrise.chat(self.format_bot_message("❌ فشل في إرسال الغولد"))
                await self.highrise.chat(self.format_bot_message("💡 جرب مرة أخرى أو تواصل مع الدعم"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في معالجة أمر إرسال الغولد"))
            print(f"خطأ في إرسال الغولد: {e}")

    def get_best_gold_item(self, amount: int) -> str:
        """تحديد أفضل نوع غولد للمبلغ المطلوب"""
        if amount >= 100:
            return "gold_bar_100"
        elif amount >= 50:
            return "gold_bar_50"
        elif amount >= 10:
            return "gold_bar_10"
        elif amount >= 5:
            return "gold_bar_5"
        else:
            return "gold_bar_1"

    async def handle_add_authorized_user(self, user: User, message: str):
        """معالج إضافة مستخدم مخول (cut_e فقط)"""
        try:
            parts = message.split()
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message("📝 الاستخدام: اضف مخول @اسم_المستخدم"))
                return

            target_username = parts[2].replace("@", "")

            if gold_tip_system:
                result = gold_tip_system.add_authorized_user(target_username, user.username)
                await self.highrise.chat(self.format_bot_message(result["message"]))

                if result["success"]:
                    await self.highrise.chat(self.format_bot_message(f"👤 بواسطة: @{user.username}"))
                    await self.highrise.chat(self.format_bot_message(f"📊 إجمالي المخولين: {gold_tip_system.get_authorized_count()}"))
            else:
                await self.highrise.chat(self.format_bot_message("❌ نظام التخويل غير متاح"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في إضافة المستخدم المخول"))
            print(f"خطأ في إضافة مخول: {e}")

    async def handle_remove_authorized_user(self, user: User, message: str):
        """معالج حذف مستخدم مخول (1Sweetei1 فقط)"""
        try:
            parts = message.split()
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message("📝 الاستخدام: حذف مخول @اسم_المستخدم"))
                return

            target_username = parts[2].replace("@", "")

            if gold_tip_system:
                result = gold_tip_system.remove_authorized_user(target_username, user.username)
                await self.highrise.chat(self.format_bot_message(result["message"]))

                if result["success"]:
                    await self.highrise.chat(self.format_bot_message(f"👤 بواسطة: @{user.username}"))
                    await self.highrise.chat(self.format_bot_message(f"📊 إجمالي المخولين: {gold_tip_system.get_authorized_count()}"))
            else:
                await self.highrise.chat(self.format_bot_message("❌ نظام التخويل غير متاح"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في حذف المستخدم المخول"))
            print(f"خطأ في حذف مخول: {e}")

    async def handle_show_authorized_users(self, user: User):
        """معالج عرض قائمة المستخدمين المخولين"""
        try:
            if not gold_tip_system:
                await self.highrise.chat(self.format_bot_message("❌ نظام التخويل غير متاح"))
                return

            authorized = gold_tip_system.get_authorized_users_list()

            if not authorized:
                await self.highrise.chat(self.format_bot_message("📝 لا يوجد مستخدمون مخولون حالياً"))
                await self.highrise.chat(self.format_bot_message("💡 1Sweetei1 يمكنه إضافة مستخدمين مخولين"))
                return

            await self.highrise.chat(self.format_bot_message("👥 ═══ المخولون لإرسال الغولد ═══"))
            await asyncio.sleep(0.5)

            # عرض المستخدمين مع تمييز المشرف الأساسي
            for i, username in enumerate(authorized):
                if username == "1Sweetei1":
                    await self.highrise.chat(self.format_bot_message(f"👑 @{username} (المشرف الأساسي)"))
                else:
                    await self.highrise.chat(self.format_bot_message(f"✅ @{username}"))
                await asyncio.sleep(0.3)

            await self.highrise.chat(self.format_bot_message(f"📊 إجمالي المخولين: {len(authorized)}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض قائمة المخولين"))
            print(f"خطأ في عرض المخولين: {e}")



    async def handle_save_real_name_with_name(self, user: User, real_name: str):
        """معالج أمر حفظ الاسم الحقيقي مع الاسم المستخرج"""
        try:
            if not real_name:
                await self.highrise.chat(self.format_bot_message("❌ يجب كتابة اسمك بعد الأمر"))
                await self.highrise.chat(self.format_bot_message("💡 مثال: ليان اسمي أحمد"))
                return

            self.user_real_names[user.username] = real_name
            self.save_user_real_names()

            await self.highrise.chat(self.format_bot_message(f"✅ تم حفظ اسمك: {real_name}"))
            await self.highrise.chat(self.format_bot_message(f"🎯 مرحباً {real_name}! سأتذكر اسمك من الآن"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ فشل في حفظ الاسم"))
            print(f"خطأ في حفظ الاسم: {e}")

    async def handle_save_real_name(self, user: User, message: str):
        """معالج أمر حفظ الاسم الحقيقي - الطريقة القديمة (لن تُستخدم)"""
        await self.highrise.chat(self.format_bot_message("❌ يجب ذكر اسمي أولاً!"))
        await self.highrise.chat(self.format_bot_message("💡 قل: ليان اسمي [اسمك] أو بوتة اسمي [اسمك]"))
        await self.highrise.chat(self.format_bot_message("📝 مثال: اسمي أحمد"))

    async def handle_get_real_name(self, user: User):
        """معالج أمر الاستعلام عن الاسم المحفوظ"""
        try:
            if user.username in self.user_real_names:
                real_name = self.user_real_names[user.username]
                await self.highrise.chat(self.format_bot_message(f"📝 اسمك المحفوظ هو: {real_name}"))
                await self.highrise.chat(self.format_bot_message(f"👋 مرحباً {real_name}! أتذكرك جيداً!"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ لم أحفظ اسمك بعد يا @{user.username}"))
                await self.highrise.chat(self.format_bot_message("💡 استخدم الأمر: اسمي [اسمك] لحفظ اسمك"))
                await self.highrise.chat(self.format_bot_message("📝 مثال: اسمي أحمد"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في الاستعلام عن الاسم"))
            print(f"خطأ في الاستعلام عن الاسم: {e}")

    async def handle_enable_triple_click_teleport(self, user: User):
        """تفعيل نظام التليبورت الثلاثي"""
        self.triple_click_teleport_enabled = True
        await self.highrise.chat(self.format_bot_message("✅ تم تفعيل نظام التليبورت الثلاثي"))

    async def handle_disable_triple_click_teleport(self, user: User):
        """إيقاف نظام التليبورت الثلاثي"""
        self.triple_click_teleport_enabled = False
        await self.highrise.chat(self.format_bot_message("⏹️ تم إيقاف نظام التليبورت الثلاثي"))

    async def handle_teleport_status(self, user: User):
        """عرض حالة نظام التليبورت"""
        status = "مفعل" if self.triple_click_teleport_enabled else "معطل"
        await self.highrise.chat(self.format_bot_message(f"📊 حالة التليبورت الثلاثي: {status}"))
        await self.highrise.chat(self.format_bot_message(f"🔢 عدد الضغطات المطلوبة: {self.required_clicks}"))

    async def handle_go_home_command(self, user: User):
        """معالج أمر العودة للموقع الأصلي"""
        try:
            await self.highrise.teleport(self.highrise.my_id, self.home_position)
            await self.highrise.chat(self.format_bot_message(f"🏠 رجعت لمكاني الأصلي بأمر من @{user.username}! ✨"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ أثناء العودة للموقع الأصلي"))
            print(f"خطأ في العودة للموقع الأصلي: {e}")

    async def handle_other_commands(self, user: User, message: str):
        """معالج الأوامر الأخرى المتبقية"""
        message_lower = message.lower().strip()

        # أمر تغيير مظهر البوت
        if message_lower.startswith("/equip"):
            await self.highrise.set_outfit(outfit=[
                Item(type='clothing',
                     amount=1,
                     id='body-flesh',
                     account_bound=False,
                     active_palette=3),
                Item(type='clothing',
                     amount=1,
                     id='hair_front-n_basic2018straightwhispybangs',
                     account_bound=False,
                     active_palette=10),
                Item(type='clothing',
                     amount=1,
                     id='eyebrow-n_dailyquest2024cutbrows',
                     account_bound=False,
                     active_palette=1),
                Item(type='clothing',
                     amount=1,
                     id='mouth-n_basic2018toothythinpeaked',
                     account_bound=False,
                     active_palette=13),
                Item(
                    type='clothing',
                    amount=1,
                    id='nose-n_dailyquest2025kireylovereal',
                ),
                Item(type='clothing',
                     amount=1,
                     id='shirt-n_pastelmallcollection2022pinkmedcorset',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='pants-n_wakeupudcskypass2023ipoppysdreamgirlshorts',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='shoes-n_dailyquestv22024bowheels',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='eye-n_salonshop2018instagrameyes',
                     account_bound=False,
                     active_palette=3),
                Item(type='clothing',
                     amount=1,
                     id='hair_back-n_hottaketwoudcgrab012024stephanieskysleeksilky',
                     account_bound=False,
                     active_palette=10),
                Item(type='clothing',
                     amount=1,
                     id='gloves-n_salonshop2018rednails',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='glasses-n_SCSpring2018glasses',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='freckle-n_basic2018freckle22',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='freckle-n_basic2018freckle35',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='freckle-n_basic2018freckle36',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='sock-n_muthurfuthuritduo2023feet',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='tattoo-n_socialmediaitemsapr2025legtattoo',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='freckle-n_basic2018freckle40',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='earrings-n_room12019goldhoops',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='handbag-n_sadspring2020roseofsadness',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='handbag-n_dailyquest2025kireylovewatch',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='hat-n_subscribercontentrecolors2024catspikeearspinkver',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='necklace-n_room12019necklace',
                     account_bound=False,
                     active_palette=-1),
                Item(type='clothing',
                     amount=1,
                     id='tattoo-n_hr4release2023fireworktattoo',
                     account_bound=False,
                     active_palette=-1),
            ])
            await self.highrise.chat(self.format_bot_message(f"👗 تم تغيير مظهر البوتة ليان بواسطة @{user.username}!"))
            return

        # أمر مشاركة رقصة floss
        if message_lower.startswith("فلوس @"):
            await self.handle_floss_share_command(user, message)
            return

        # أوامر الحركة الفردية والثنائية
        if "@" in message:
            await self.handle_dual_emote_command(user, message)
            return

        # أوامر الحركة المفردة - تستمر إلى ما لا نهاية مع توقف تلقائي
        for emote_name, emote_info in emote_mapping.items():
            if message_lower == emote_name.lower():
                try:
                    # إيقاف أي حركة سابقة تلقائياً
                    if user.id in self.user_emote_loops:
                        await self.stop_emote_loop(user.id)

                    # بدء الحركة الجديدة فوراً
                    self.user_emote_loops[user.id] = "single_emote"
                    asyncio.create_task(self.continuous_single_emote(user.id, emote_info["value"]))
                    return
                except Exception as e:
                    print(f"خطأ في إرسال الحركة: {e}")
                    return

        # باقي الأوامر المعقدة
        await self.handle_advanced_commands(user, message)

    async def handle_floss_share_command(self, user: User, message: str):
        """معالج أمر مشاركة رقصة floss"""
        try:
            target_username = message.split("@")[1].strip()
            response = await self.highrise.get_room_users()
            users = [content[0] for content in response.content]
            target_user = next((u for u in users if u.username.lower() == target_username.lower()), None)

            if target_user:
                # إيقاف أي حركات سابقة للمستخدمين
                if user.id in self.user_emote_loops:
                    await self.stop_emote_loop(user.id)
                if target_user.id in self.user_emote_loops:
                    await self.stop_emote_loop(target_user.id)

                # بدء رقصة floss المستمرة لكلا المستخدمين
                self.user_emote_loops[user.id] = "shared_floss"
                self.user_emote_loops[target_user.id] = "shared_floss"

                asyncio.create_task(self.continuous_shared_floss(user.id, target_user.id, user.username, target_username))
                await self.highrise.chat(self.format_bot_message(f"🕺💃 @{user.username} و @{target_username} يرقصان الفلوس معاً! 🎉"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود"))
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: فلوس @اسم_المستخدم"))
        except Exception as e:
            print(f"خطأ في مشاركة رقصة floss: {e}")

    async def handle_dual_emote_command(self, user: User, message: str):
        """معالج أوامر الحركة الثنائية المحسن"""
        try:
            parts = message.split("@")
            if len(parts) < 2:
                return

            emote_name = parts[0].strip().lower()
            target_username = parts[1].strip()

            if emote_name in emote_mapping:
                response = await self.highrise.get_room_users()
                users = [content[0] for content in response.content]
                target_user = next((u for u in users if u.username.lower() == target_username.lower()), None)

                if target_user:
                    # إيقاف أي حركات سابقة للمستخدمين
                    if user.id in self.user_emote_loops:
                        await self.stop_emote_loop(user.id)
                    if target_user.id in self.user_emote_loops:
                        await self.stop_emote_loop(target_user.id)

                    # بدء الحركة المستمرة لكلا المستخدمين
                    emote_info = emote_mapping[emote_name]
                    self.user_emote_loops[user.id] = "shared_emote"
                    self.user_emote_loops[target_user.id] = "shared_emote"

                    asyncio.create_task(self.continuous_shared_emote(user.id, target_user.id, emote_info["value"], user.username, target_username))
                    await self.highrise.chat(self.format_bot_message(f"🎭 @{user.username} و @{target_username} ينفذان حركة {emote_name} معاً بشكل مستمر! ✨"))
                else:
                    await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود"))
        except Exception as e:
            print(f"خطأ في الحركة الثنائية: {e}")

    async def handle_advanced_commands(self, user: User, message: str):
        """معالج الأوامر المتقدمة"""
        message_lower = message.lower().strip()

        # أمر الحركة العشوائية
        if message_lower in ["rd", "رقصات"]:
            try:
                # إيقاف أي حركة سابقة تلقائياً
                if user.id in self.user_emote_loops:
                    await self.stop_emote_loop(user.id)

                # اختيار حركة عشوائية من قائمة الحركات المتاحة
                emote_name = random.choice(list(emote_mapping.keys()))
                emote_info = emote_mapping[emote_name]
                emote_to_send = emote_info["value"]
                await self.highrise.send_emote(emote_to_send, user.id)
            except Exception as e:
                print(f"خطأ في الحركة العشوائية: {e}")
            return

        # أمر بدء الرقص المستمر
        if message_lower == "رقصني":
            # إيقاف أي حركة سابقة تلقائياً
            if user.id in self.user_emote_loops:
                await self.stop_emote_loop(user.id)

            # بدء الرقص العشوائي الجديد
            await self.start_random_emote_loop(user.id)
            return

        # أمر إيقاف الرقص
        if message_lower in ["stop", "توقف", "dur", "0"]:
            if user.id in self.user_emote_loops:
                await self.stop_emote_loop(user.id)
                await self.highrise.chat(self.format_bot_message(f"⏹️ توقف @{user.username} عن الرقص"))
            return

        # أوامر أخرى...
        await self.handle_moderation_commands(user, message)

    async def handle_user_info_command(self, user: User, message: str):
        """معالج أمر معلومات المستخدم"""
        try:
            # التأكد من وجود webapi
            if not hasattr(self, 'webapi') or self.webapi is None:
                await self.highrise.chat(self.format_bot_message("❌ خدمة الوصول للمعلومات غير متاحة حالياً"))
                return

            target_username = message.split("@")[1].strip()
            # استخدام الدالة الجديدة المحسنة
            await self.get_detailed_userinfo(user, target_username)
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: ik @اسم_المستخدم"))

    async def handle_moderation_commands(self, user: User, message: str):
        """معالج أوامر الإشراف والتحكم"""
        message_lower = message.lower().strip()

        # أمر الطرد
        if message_lower.startswith("kick") and await self.is_user_allowed(user):
            await self.handle_kick_command(user, message)
            return

        # أوامر النقل والتحكم الأخرى
        if message_lower.startswith("--") and await self.is_user_allowed(user):
            await self.handle_random_teleport_command(user, message)
            return

        # أوامر تعديل الموضع
        if message_lower.startswith("+x") or message_lower.startswith("-x"):
            await self.adjust_position(user, message_lower, 'x')
        elif message_lower.startswith("+y") or message_lower.startswith("-y"):
            await self.adjust_position(user, message_lower, 'y')
        elif message_lower.startswith("+z") or message_lower.startswith("-z"):
            await self.adjust_position(user, message_lower, 'z')

        # أمر التبديل
        allowed_commands = ["بدل", "de", "değiş", "değis", "degis"]
        if any(message_lower.startswith(command) for command in allowed_commands) and await self.is_user_allowed(user):
            await self.handle_switch_command(user, message)

        # أمر جلب مستخدم - نقل فوري (محدود للـ user_list فقط)
        if (message_lower.startswith("هاااات") or message_lower.startswith("bاتتr") or message_lower.startswith("جتتيب")):
            if await self.is_user_allowed_for_restricted_commands(user):
                # منع جلب 1Sweetei1
                try:
                    target_username = message.split("@")[1].strip()
                    if target_username.lower() == "1Sweetei1":
                        await self.highrise.chat(self.format_bot_message("⛔ لا يمكن جلب صاحب البوت!"))
                        return
                except:
                    pass
                await self.handle_bring_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للأعضاء النشطين في البوت فقط"))
            return

        # أمر التتبع (محدود للـ user_list فقط)
        if message_lower.startswith("تبتع") or message_lower.startswith("tتp") or message_lower.startswith("روتح"):
            if await self.is_user_allowed_for_restricted_commands(user):
                await self.handle_follow_command(user, message)
            else:
                await self.highrise.chat(self.format_bot_message("⛔ هذا الأمر مخصص للأعضاء النشطين في البوت فقط"))
            return

        # أوامر أخرى...
        print(f"أمر غير معروف من {user.username}: {message}")

    async def handle_kick_command(self, user: User, message: str):
        """معالج أمر الطرد"""
        try:
            parts = message.split()
            if len(parts) != 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: kick @اسم_المستخدم"))
                return

            username = parts[1].replace("@", "")
            room_users = await self.highrise.get_room_users()

            target_user = next((u for u, _ in room_users.content if u.username.lower() == username.lower()), None)

            if target_user:
                await self.highrise.moderate_room(target_user.id, "kick")
                self.log_ban_action(user.username, target_user.username)
                await self.highrise.chat(self.format_bot_message(f"🚫 تم طرد @{target_user.username} بواسطة @{user.username}"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{username} غير موجود في الغرفة"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في عملية الطرد"))
            print(f"خطأ في أمر الطرد: {e}")

    async def handle_random_teleport_command(self, user: User, message: str):
        """معالج أمر النقل العشوائي"""
        try:
            parts = message.split()
            if len(parts) == 2 and parts[1].startswith("@"):
                target_username = parts[1][1:]
                room_users = await self.highrise.get_room_users()
                target_user = next((u for u, _ in room_users.content
                                  if u.username.lower() == target_username.lower()
                                  and u.username.lower() not in [h.lower() for h in self.haricler]), None)

                if target_user:
                    random_pos = Position(random.randint(0, 40), random.randint(0, 40), random.randint(0, 40))
                    await self.teleport(target_user, random_pos)
                    await self.highrise.chat(self.format_bot_message(f"🎯 تم نقل @{target_username} إلى موقع عشوائي!"))
                else:
                    await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود أو محمي"))
        except Exception as e:
            print(f"خطأ في النقل العشوائي: {e}")

    async def adjust_position(self, user: User, message: str, axis: str) -> None:
        """تعديل موضع المستخدم بناءً على الأوامر"""
        try:
            adjustment = int(message[2:])
            if message.startswith("-"):
                adjustment *= -1

            room_users = await self.highrise.get_room_users()
            user_position = None

            for user_obj, pos in room_users.content:
                if user_obj.id == user.id:
                    user_position = pos
                    break

            if user_position:
                new_position = None
                if axis == 'x':
                    new_position = Position(user_position.x + adjustment, user_position.y, user_position.z, user_position.facing)
                elif axis == 'y':
                    new_position = Position(user_position.x, user_position.y + adjustment, user_position.z, user_position.facing)
                elif axis == 'z':
                    new_position = Position(user_position.x, user_position.y, user_position.z + adjustment, user_position.facing)

                await self.teleport(user, new_position)
                await self.highrise.chat(self.format_bot_message(f"⬆️ تم تعديل موضعك على المحور {axis} بـ {adjustment} وحدات."))
            else:
                await self.highrise.chat(self.format_bot_message("❌ لم يتم العثور على موضعك الحالي."))

        except ValueError:
            await self.highrise.chat(self.format_bot_message("❌ قيمة غير صالحة. استخدم +x/-x أو +y/-y أو +z/-z متبوعة برقم."))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ أثناء تعديل الموضع."))
            print(f"خطأ في تعديل الموضع: {e}")

    async def handle_switch_command(self, user: User, message: str):
        """تبديل الأماكن مع مستخدم آخر"""
        try:
            target_username = message.split("@")[1].strip()
            await self.switch_users(user, target_username)
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: بدل @اسم_المستخدم"))

    async def switch_users(self, user: User, target_username: str) -> None:
        """تنفيذ عملية تبديل الأماكن"""
        if target_username.lower() in [h.lower() for h in self.haricler]:
            await self.highrise.chat(self.format_bot_message(f"⛔ @{target_username} موجود في قائمة الاستثناءات ولا يمكن تبديل الأماكن معه."))
            return

        try:
            room_users = await self.highrise.get_room_users()
            maker_position = None
            for maker_user, maker_position in room_users.content:
                if maker_user.id == user.id:
                    break

            target_position = None
            target_user = None
            for target_user_obj, position in room_users.content:
                if target_user_obj.username.lower() == target_username.lower():
                    target_position = position
                    target_user = target_user_obj
                    break

            if maker_position and target_position and target_user:
                await self.teleport(user, Position(target_position.x + 0.0001, target_position.y, target_position.z, target_position.facing))
                await self.teleport(target_user, Position(maker_position.x + 0.0001, maker_position.y, maker_position.z, maker_position.facing))
                await self.highrise.chat(self.format_bot_message(f"🔄 تم تبديل الأماكن بين @{user.username} و @{target_username}!"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود أو حدث خطأ."))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ فشل في تبديل الأماكن."))
            print(f"خطأ في تبديل الأماكن: {e}")

    async def handle_follow_command(self, user: User, message: str):
        """معالج أمر التتبع"""
        try:
            target_username = message.split("@")[1].strip()
            await self.teleport_to_user(user, target_username)
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: تبع @اسم_المستخدم"))

    async def teleport_to_user(self, user: User, target_username: str) -> None:
        """نقل المستخدم إلى مستخدم آخر"""
        try:
            room_users = await self.highrise.get_room_users()
            for target, position in room_users.content:
                if target.username.lower() == target_username.lower():
                    # حساب موقع قريب من الهدف
                    new_pos = Position(position.x + random.uniform(-1, 1), position.y, position.z + random.uniform(-1, 1), position.facing)
                    await self.teleport(user, new_pos)
                    await self.highrise.chat(self.format_bot_message(f"🚶‍♂️ @{user.username} يتبع @{target_username}!"))
                    break
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة."))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message(f"❌ حدث خطأ أثناء محاولة التتبع."))
            print(f"خطأ في تتبع المستخدم: {e}")

    async def handle_bring_command(self, user: User, message: str):
        """معالج أمر جلب مستخدم"""
        try:
            target_username = message.split("@")[1].strip()
            await self.teleport_user_next_to(target_username, user)
        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: هات @اسم_المستخدم"))

    async def teleport_user_next_to(self, target_username: str, requester_user: User) -> None:
        """نقل مستخدم معين ليصبح بجانب المستخدم الطالب - نقل فوري"""
        if target_username.lower() in [h.lower() for h in self.haricler]:
            await self.highrise.chat(self.format_bot_message(f"⛔ @{target_username} موجود في قائمة الاستثناءات ولا يمكن جلبه."))
            return

        try:
            room_users = await self.highrise.get_room_users()
            requester_position = None
            target_user = None

            # البحث عن موقع المستخدم الطالب
            for user, position in room_users.content:
                if user.id == requester_user.id:
                    requester_position = position
                    break

            # البحث عن المستخدم المطلوب جلبه
            for user, position in room_users.content:
                if user.username.lower() == target_username.lower():
                    target_user = user
                    break

            if target_user and requester_position:
                # نقل المستخدم فوراً إلى موقع قريب من الطالب
                bring_position = Position(
                    requester_position.x + 1.0,
                    requester_position.y,
                    requester_position.z + 1.0,
                    requester_position.facing
                )
                await self.highrise.teleport(target_user.id, bring_position)
                await self.highrise.chat(self.format_bot_message(f"⚡ تم جلب @{target_username} فوراً بواسطة @{requester_user.username}!"))
            elif not target_user:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة."))
            else:
                await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في تحديد الموقع."))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ فشل في جلب المستخدم."))
            print(f"خطأ في جلب المستخدم: {e}")

    async def on_tip(self, sender: User, receiver: User, tip: CurrencyItem | Item) -> None:
        """معالج الإكراميات"""
        try:
            # استخراج معلومات التيب بأمان وتحويلها لنصوص
            tip_amount = getattr(tip, 'amount', 1)
            tip_type = getattr(tip, 'type', 'unknown')

            # تحويل نوع التيب إلى نص آمن للـ JSON
            if hasattr(tip_type, 'value'):
                tip_type_str = str(tip_type.value)
            elif hasattr(tip_type, 'name'):
                tip_type_str = str(tip_type.name)
            else:
                tip_type_str = str(tip_type)

            # تسجيل الإكرامية في النظام
            if gold_tip_system:
                gold_tip_system.log_individual_tip(
                    sender.username,
                    receiver.username,
                    tip_amount,
                    tip_type_str  # استخدام النص المحول
                )

            message = f"🎁 {sender.username} أرسل {tip_amount} 🎁 لـ {receiver.username}. شكراً جزيلاً! 🎁"
            await self.highrise.chat(message)

            # إضافة تفاعل للمرسل والمستقبل
            if vip_system:
                # تفاعل للمرسل
                sender_result = vip_system.add_interaction(sender.username)
                if sender_result.get("level_up"):
                    await asyncio.sleep(1)
                    await self.announce_level_up(sender.username, sender_result)

                # تفاعل للمستقبل
                receiver_result = vip_system.add_interaction(receiver.username)
                if receiver_result.get("level_up"):
                    await asyncio.sleep(2)
                    await self.announce_level_up(receiver.username, receiver_result)

            # تحديث محفظة البوت إذا كان المستقبل هو البوت
            if hasattr(self.highrise, 'my_id') and receiver.id == getattr(self.highrise, 'my_id', None):
                wallet = self.load_bot_wallet()
                wallet['gold'] = wallet.get('gold', 0) + tip_amount
                self.save_bot_wallet()

        except Exception as e:
            print(f"خطأ في معالج الإكراميات: {e}")
            # رسالة احتياطية
            try:
                amount = getattr(tip, 'amount', 'مجهول')
                message = f"🎁 {sender.username} أرسل {amount} لـ {receiver.username}. شكراً جزيلاً!"
                await self.highrise.chat(message)
            except:
                message = f"🎁 {sender.username} أرسل إكرامية لـ {receiver.username}.شكراً جزيلاً!"
                await self.highrise.chat(message)

    async def run(self, room_id, token) -> None:
        await __main__.main(self, room_id, token)


    async def reset_target_position(self, target_user_obj: User, initial_position: Position) -> None:
        """إعادة المستخدم إلى موقعه الأصلي"""
        try:
            while True:
                room_users = await self.highrise.get_room_users()
                current_position = next((position for user, position in room_users.content if user.id == target_user_obj.id), None)

                if current_position and current_position != initial_position:
                    await self.teleport(target_user_obj, initial_position)

                await asyncio.sleep(1)

        except asyncio.CancelledError:
            pass
        except Exception as e:
            print(f"خطأ في مراقبة الموضع: {e}")

    async def freeze_user_position(self, target_user: User, freeze_position: Position) -> None:
        """تعليق المستخدم في موقع محدد"""
        try:
            while True:
                # التحقق من موقع المستخدم كل ثانية
                room_users = await self.highrise.get_room_users()
                current_position = next((pos for u, pos in room_users.content if u.id == target_user.id), None)

                if current_position:
                    # التحقق من المسافة بين الموقع الحالي والموقع المحدد
                    distance = ((current_position.x - freeze_position.x) ** 2 +
                              (current_position.y - freeze_position.y) ** 2 +
                              (current_position.z - freeze_position.z) ** 2) ** 0.5

                    # إذا تحرك المستخدم أكثر من 0.5 وحدة، أعده للموقع المحدد
                    if distance > 0.5:
                        await self.highrise.teleport(target_user.id, freeze_position)

                await asyncio.sleep(0.5)  # فحص كل نصف ثانية لاستجابة أسرع

        except asyncio.CancelledError:
            print(f"تم إلغاء تعليق المستخدم {target_user.username}")
        except Exception as e:
            print(f"خطأ في تعليق المستخدم {target_user.username}: {e}")

    async def infinite_swing(self, target_user: User) -> None:
        """أرجحة لا نهائية للمستخدم"""
        try:
            swing_count = 0
            while True:
                # إحداثيات عشوائية للمرجحة
                positions = [
                    Position(random.uniform(0, 30), random.uniform(0, 15), random.uniform(0, 30)),
                    Position(random.uniform(0, 30), random.uniform(5, 20), random.uniform(0, 30)),
                    Position(random.uniform(0, 30), random.uniform(0, 10), random.uniform(0, 30))
                ]

                for pos in positions:
                    await self.teleport(target_user, pos)
                    await asyncio.sleep(0.3)  # تأخير قصير بين النقلات

                swing_count += 1
                if swing_count % 10 == 0:  # رسالة كل 10 أرجحات
                    await self.highrise.chat(self.format_bot_message(f"🎢 @{target_user.username} استمتع بالأرجحة! العدد: {swing_count}"))

                await asyncio.sleep(0.2)  # تأخير قصير قبل الدورة التالية

        except asyncio.CancelledError:
            print(f"تم إيقاف الأرجحة اللانهائية لـ {target_user.username}")
        except Exception as e:
            print(f"خطأ في الأرجحة اللانهائية: {e}")

    async def follow_user(self, target_user: User) -> None:
        """تتبع المستخدم المحدد"""
        retry_count = 0
        max_retries = 5

        try:
            while retry_count < max_retries:
                try:
                    room_users = await self.highrise.get_room_users()
                    target_position = None

                    # البحث عن موقع الهدف
                    for user, position in room_users.content:
                        if user.id == target_user.id:
                            target_position = position
                            break

                    if target_position:
                        # نقل البوت إلى موقع قريب من الهدف
                        follow_position = Position(
                            target_position.x + random.uniform(-1, 1),
                            target_position.y,
                            target_position.z + random.uniform(-1, 1),
                            target_position.facing
                        )

                        await self.highrise.walk_to(follow_position)
                        retry_count = 0  # إعادة تعيين العداد عند النجاح

                    await asyncio.sleep(1.5)  # فحص كل ثانية ونصف

                except Exception as e:
                    if "transport" in str(e).lower() or "connection" in str(e).lower():
                        retry_count += 1
                        wait_time = min(10, 2 * retry_count)
                        print(f"خطأ اتصال في التتبع، محاولة {retry_count}/{max_retries} خلال {wait_time}ث")
                        await asyncio.sleep(wait_time)
                        continue
                    else:
                        raise e

        except asyncio.CancelledError:
            print(f"تم إيقاف تتبع {target_user.username}")
        except Exception as e:
            print(f"خطأ حرج في تتبع المستخدم: {e}")

    async def follow_cut_e(self) -> None:
        """تتبع المستخدم 1Sweetei1 بشكل خاص"""
        retry_count = 0
        max_retries = 5

        try:
            while retry_count < max_retries:
                try:
                    room_users = await self.highrise.get_room_users()
                    cut_e_position = None

                    # البحث عن موقع cut_e
                    for user, position in room_users.content:
                        if user.username == "1Sweetei1":
                            cut_e_position = position
                            break

                    if cut_e_position:
                        # حساب موقع قريب من cut_e
                        follow_position = Position(
                            cut_e_position.x + random.uniform(-1.5, 1.5),
                            cut_e_position.y,
                            cut_e_position.z + random.uniform(-1.5, 1.5),
                            cut_e_position.facing
                        )

                        await self.highrise.walk_to(follow_position)
                        retry_count = 0  # إعادة تعيين العداد عند النجاح

                    await asyncio.sleep(1.5)  # فحص كل ثانية ونصف

                except Exception as e:
                    if "transport" in str(e).lower() or "connection" in str(e).lower():
                        retry_count += 1
                        wait_time = min(10, 2 * retry_count)
                        print(f"خطأ اتصال في تتبع cut_e، محاولة {retry_count}/{max_retries} خلال {wait_time}ث")
                        await asyncio.sleep(wait_time)
                        continue
                    else:
                        raise e

        except asyncio.CancelledError:
            print("تم إيقاف تتبع 1Sweetei1")
        except Exception as e:
            print(f"خطأ حرج في تتبع 1Sweetei1: {e}")

    # إضافة الدوال المفقودة
    async def teleport(self, user: User, position: Position):
        """دالة النقل"""
        try:
            await self.highrise.teleport(user.id, position)
        except Exception as e:
            print(f"خطأ في النقل: {e}")

    async def is_user_allowed(self, user: User) -> bool:
        """فحص إذا كان المستخدم مصرح له"""
        return user.username in self.haricler or user.username in self.user_list or user.username in self.special_users

    async def is_user_allowed_for_restricted_commands(self, user: User) -> bool:
        """فحص إذا كان المستخدم مصرح له للأوامر المحدودة (user_list فقط)"""
        return user.username in self.user_list

    def is_admin_user(self, user: User) -> bool:
        """فحص إذا كان المستخدم مشرف"""
        if admin_system:
            return admin_system.is_admin(user.username)
        return user.username == "1Sweetei1"

    async def handle_emote_command(self, user_id: str, emote_name: str):
        """معالج أوامر الحركة"""
        try:
            if emote_name in emote_mapping:
                emote_to_send = emote_mapping[emote_name]["value"]
                await self.highrise.send_emote(emote_to_send, user_id)
        except Exception as e:
            print(f"خطأ في إرسال الحركة: {e}")

    async def start_random_emote_loop(self, user_id: str) -> None:
        """بدء حلقة حركات عشوائية غير محدودة"""
        self.user_emote_loops[user_id] = "dancing"
        try:
            while self.user_emote_loops.get(user_id) == "dancing":
                # اختيار حركة عشوائية من قائمة الحركات المتاحة
                emote_name = random.choice(list(emote_mapping.keys()))
                emote_info = emote_mapping[emote_name]
                emote_to_send = emote_info["value"]
                emote_duration = emote_info.get("time", 3.0)  # الحصول على مدة الحركة أو 3 ثوان افتراضياً

                await self.highrise.send_emote(emote_to_send, user_id)

                # انتظار مدة الحركة كاملة مع إضافة ثانية واحدة للتأكد من الاكتمال
                wait_time = max(emote_duration + 1.0, 3.0)
                await asyncio.sleep(wait_time)
        except Exception as e:
            print(f"خطأ في حلقة الحركات العشوائية: {e}")
        finally:
            if user_id in self.user_emote_loops:
                del self.user_emote_loops[user_id]

    async def stop_emote_loop(self, user_id: str) -> None:
        """إيقاف حلقة الحركات"""
        if user_id in self.user_emote_loops:
            del self.user_emote_loops[user_id]
            # انتظار قصير للتأكد من إيقاف الحركة السابقة
            await asyncio.sleep(0.2)

    async def continuous_single_emote(self, user_id: str, emote_value: str) -> None:
        """تنفيذ حركة واحدة بشكل مستمر"""
        try:
            # العثور على مدة الحركة من قاموس الحركات
            emote_duration = 3.0  # مدة افتراضية

            # البحث في قاموس الحركات الرئيسي
            for emote_name, emote_info in emote_mapping.items():
                if emote_info["value"] == emote_value:
                    emote_duration = emote_info.get("time", 3.0)
                    break

            # البحث في قاموس الحركات المختارة
            if emote_duration == 3.0:  # إذا لم نجدها في القاموس الرئيسي
                for emote_name, emote_info in secili_emote.items():
                    if emote_info["value"] == emote_value:
                        emote_duration = emote_info.get("time", 3.0)
                        break

            while self.user_emote_loops.get(user_id) == "single_emote":
                await self.highrise.send_emote(emote_value, user_id)

                # انتظار مدة الحركة كاملة مع إضافة ثانية واحدة للتأكد من الاكتمال
                wait_time = max(emote_duration + 1.0, 3.0)
                await asyncio.sleep(wait_time)
        except Exception as e:
            print(f"خطأ في الحركة المستمرة: {e}")
        finally:
            if user_id in self.user_emote_loops:
                del self.user_emote_loops[user_id]

    async def continuous_shared_floss(self, user1_id: str, user2_id: str, user1_name: str, user2_name: str) -> None:
        """تنفيذ رقصة floss مشتركة مستمرة"""
        try:
            floss_duration = 21.329661  # مدة رقصة floss

            while (self.user_emote_loops.get(user1_id) == "shared_floss" and
                   self.user_emote_loops.get(user2_id) == "shared_floss"):

                # تنفيذ الرقصة لكلا المستخدمين بنفس الوقت
                await self.highrise.send_emote("dance-floss", user1_id)
                await self.highrise.send_emote("dance-floss", user2_id)

                # انتظار مدة الرقصة مع إضافة ثانية للتأكد
                wait_time = floss_duration + 1.0
                await asyncio.sleep(wait_time)

        except Exception as e:
            print(f"خطأ في رقصة floss المشتركة: {e}")
        finally:
            # تنظيف حالة المستخدمين
            if user1_id in self.user_emote_loops and self.user_emote_loops[user1_id] == "shared_floss":
                del self.user_emote_loops[user1_id]
            if user2_id in self.user_emote_loops and self.user_emote_loops[user2_id] == "shared_floss":
                del self.user_emote_loops[user2_id]

    async def continuous_shared_emote(self, user1_id: str, user2_id: str, emote_value: str, user1_name: str, user2_name: str) -> None:
        """تنفيذ حركة مشتركة مستمرة"""
        try:
            # العثور على مدة الحركة
            emote_duration = 3.0  # مدة افتراضية

            for emote_name, emote_info in emote_mapping.items():
                if emote_info["value"] == emote_value:
                    emote_duration = emote_info.get("time", 3.0)
                    break

            while (self.user_emote_loops.get(user1_id) == "shared_emote" and
                   self.user_emote_loops.get(user2_id) == "shared_emote"):

                # تنفيذ الحركة لكلا المستخدمين بنفس الوقت
                await self.highrise.send_emote(emote_value, user1_id)
                await self.highrise.send_emote(emote_value, user2_id)

                # انتظار مدة الحركة مع إضافة ثانية للتأكد
                wait_time = max(emote_duration + 1.0, 3.0)
                await asyncio.sleep(wait_time)

        except Exception as e:
            print(f"خطأ في الحركة المشتركة: {e}")
        finally:
            # تنظيف حالة المستخدمين
            if user1_id in self.user_emote_loops and self.user_emote_loops[user1_id] == "shared_emote":
                del self.user_emote_loops[user1_id]
            if user2_id in self.user_emote_loops and self.user_emote_loops[user2_id] == "shared_emote":
                del self.user_emote_loops[user2_id]

    async def periodic_cleanup(self):
        """تنظيف دوري للعضويات المنتهية كل ساعة"""
        while True:
            try:
                await asyncio.sleep(3600)  # انتظار ساعة
                if vip_system:
                    expired = vip_system.cleanup_expired_vips()
                    if expired:
                        print(f"🧹 تنظيف دوري: تم حذف {len(expired)} عضوية منتهية")
            except Exception as e:
                print(f"خطأ في التنظيف الدوري: {e}")
                await asyncio.sleep(300)  # انتظار 5 دقائق في حالة الخطأ

    async def safe_chat(self, message: str):
        """إرسال رسالة بشكل آمن مع معالجة أخطاء الاتصال"""
        max_retries = 3
        retry_count = 0

        while retry_count < max_retries:
            try:
                await self.highrise.chat(message)
                return  # نجح الإرسال
            except Exception as e:
                error_str = str(e).lower()
                if any(keyword in error_str for keyword in ["transport", "connection", "closing", "multilogin"]):
                    retry_count += 1
                    if retry_count < max_retries:
                        print(f"خطأ في الإرسال، إعادة المحاولة {retry_count}/{max_retries}")
                        await asyncio.sleep(1)
                        continue
                    else:
                        print(f"فشل في إرسال الرسالة بعد {max_retries} محاولات: {e}")
                        return
                else:
                    print(f"خطأ في إرسال الرسالة: {e}")
                    return

    async def send_long_message(self, message: str, max_length: int = 180):
        """تقسيم وإرسال الرسائل الطويلة"""
        try:
            if len(message) <= max_length:
                await self.safe_chat(self.format_bot_message(message))
                return

            # تقسيم الرسالة بناءً على أسطر جديدة أولاً
            lines = message.split('\n')
            current_chunk = ""

            for line in lines:
                if len(current_chunk + line + '\n') <= max_length:
                    current_chunk += line + '\n'
                else:
                    if current_chunk.strip():
                        await self.safe_chat(self.format_bot_message(current_chunk.strip()))
                        await asyncio.sleep(0.5)
                    current_chunk = line + '\n'

            # إرسال الجزء الأخير إذا كان موجوداً
            if current_chunk.strip():
                await self.safe_chat(self.format_bot_message(current_chunk.strip()))

        except Exception as e:
            print(f"خطأ في إرسال الرسالة الطويلة: {e}")
            # في حالة الخطأ، أرسل رسالة مختصرة
            try:
                await self.safe_chat(self.format_bot_message("🤖 أنا ليان A.300_! صنعني @1Sweetei1 👨‍💻"))
            except:
                pass

    async def get_detailed_userinfo(self, user: User, target_username: str) -> None:
        try:
            # التأكد من وجود webapi
            if not hasattr(self, 'webapi') or self.webapi is None:
                await self.highrise.chat(self.format_bot_message("❌ خدمة الوصول للمعلومات غير متاحة حالياً"))
                return

            user_info = await self.webapi.get_users(username=target_username, limit=1)

            if not user_info.users:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم {target_username} غير موجود"))
                return

            user_id = user_info.users[0].user_id
            detailed_info = await self.webapi.get_user(user_id)

            # معلومات أساسية مع معالجة الأخطاء
            username = getattr(detailed_info.user, 'username', target_username)
            display_name = getattr(detailed_info.user, 'display_name', None) or "غير محدد"
            bio = getattr(detailed_info.user, 'bio', None) or "لا يوجد بايو"

            # إحصائيات مع معالجة الأخطاء
            followers = getattr(detailed_info.user, 'num_followers', 0) or 0
            following = getattr(detailed_info.user, 'num_following', 0) or 0
            friends = getattr(detailed_info.user, 'num_friends', 0) or 0

            # معلومات إضافية مع معالجة الأخطاء
            country = getattr(detailed_info.user, 'country_code', None) or "غير محدد"

            # معالجة تاريخ الانضمام
            joined_at_obj = getattr(detailed_info.user, 'joined_at', None)
            if joined_at_obj:
                try:
                    joined_at = joined_at_obj.strftime("%Y/%m/%d")
                    joined_date = joined_at_obj.date()
                    today = datetime.now().date()
                    days_since_joined = (today - joined_date).days
                except:
                    joined_at = "غير محدد"
                    days_since_joined = "غير محدد"
            else:
                joined_at = "غير محدد"
                days_since_joined = "غير محدد"

            # معالجة آخر ظهور
            last_online_obj = getattr(detailed_info.user, 'last_online_in', None)
            if last_online_obj:
                try:
                    last_online = last_online_obj.strftime("%Y/%m/%d %H:%M")
                except:
                    last_online = "غير محدد"
            else:
                last_online = "غير محدد"

            # معالجة معلومات الفريق
            crew = getattr(detailed_info.user, 'crew', None)
            if crew and hasattr(crew, 'name'):
                crew_name = crew.name
            else:
                crew_name = "لا يوجد فريق"

            # =============== المعلومات الإضافية الجديدة ===============
            
            # 1. الموقع في الغرفة
            room_position = "غير موجود في الغرفة"
            is_in_room = False
            try:
                room_users = await self.highrise.get_room_users()
                for u_obj, pos in room_users.content:
                    if u_obj.username.lower() == target_username.lower():
                        room_position = f"X: {pos.x:.1f}, Y: {pos.y:.1f}, Z: {pos.z:.1f}"
                        is_in_room = True
                        break
            except Exception as e:
                print(f"خطأ في جلب موقع المستخدم: {e}")

            # 2. معلومات العضوية (VIP)
            vip_status = "عضو عادي"
            vip_details = ""
            if vip_system:
                if vip_system.is_vip(target_username):
                    vip_info = vip_system.get_vip_info(target_username)
                    vip_status = f"عضو VIP 👑"
                    vip_details = f" (ينتهي خلال {vip_info['days_left']} يوم)"
                
                # معلومات المستوى
                level_info = vip_system.get_user_level_info(target_username)
                user_level = f"المستوى {level_info['level']} ({level_info['interactions']} تفاعل)"
            else:
                user_level = "نظام المستويات غير متاح"

            # 3. الاسم المحفوظ
            saved_name = "لا يوجد اسم محفوظ"
            if target_username in self.user_real_names:
                saved_name = self.user_real_names[target_username]

            # 4. آخر ظهور في الغرفة (معلومة منفصلة عن النظام العام)
            last_room_activity = "غير متاح" if not is_in_room else "متواجد حالياً"

            # =============== عرض المعلومات ===============
            
            # إرسال المعلومات على مراحل منفصلة
            await self.highrise.chat(self.format_bot_message(f"📋 معلومات شاملة عن @{username}"))
            await asyncio.sleep(0.5)

            await self.highrise.chat(self.format_bot_message(f"👤 الاسم المعروض: {display_name}"))
            await asyncio.sleep(0.3)
            
            # الاسم المحفوظ
            await self.highrise.chat(self.format_bot_message(f"💾 الاسم المحفوظ: {saved_name}"))
            await asyncio.sleep(0.3)

            # تقسيم البايو إذا كان طويلاً
            if len(bio) > 80:
                await self.highrise.chat(self.format_bot_message(f"📝 البايو:"))
                await asyncio.sleep(0.3)
                await self.highrise.chat(self.format_bot_message(f"{bio}"))
            else:
                await self.highrise.chat(self.format_bot_message(f"📝 البايو: {bio}"))
            await asyncio.sleep(0.3)

            # معلومات الغرفة والعضوية
            await self.highrise.chat(self.format_bot_message(f"🏠 ═══ معلومات الغرفة ═══"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"📍 الموقع: {room_position}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👑 العضوية: {vip_status}{vip_details}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🏆 {user_level}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🕐 آخر نشاط: {last_room_activity}"))
            await asyncio.sleep(0.5)

            await self.highrise.chat(self.format_bot_message(f"📊 ═══ الإحصائيات ═══"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👥 المتابعين: {followers:,}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"➡️ يتابع: {following:,}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👫 الأصدقاء: {friends:,}"))
            await asyncio.sleep(0.5)

            await self.highrise.chat(self.format_bot_message(f"🌍 ═══ معلومات إضافية ═══"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🌎 البلد: {country}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"📅 انضم في: {joined_at}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"⏰ منذ: {days_since_joined} يوم"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🕐 آخر ظهور: {last_online}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👥 الفريق: {crew_name}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"💫 معرف المستخدم: {user_id}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message(f"❌ خطأ في جلب معلومات المستخدم: {str(e)}"))
            print(f"Error getting user info: {e}")
            # استخدام الدالة البديلة في حالة الخطأ
            try:
                await self.userinfo(user, target_username)
            except:
                await self.highrise.chat(self.format_bot_message("❌ فشل في جلب معلومات المستخدم بجميع الطرق المتاحة"))

    async def userinfo(self, user: User, target_username: str) -> None:
        try:
            # التأكد من وجود webapi
            if not hasattr(self, 'webapi') or self.webapi is None:
                await self.highrise.chat(self.format_bot_message("❌ خدمة الوصول للمعلومات غير متاحة حالياً"))
                return

            user_info = await self.webapi.get_users(username=target_username, limit=1)

            if not user_info.users:
                await self.highrise.chat(self.format_bot_message("❌ المستخدم غير موجود"))
                return

            user_id = user_info.users[0].user_id
            detailed_user_info = await self.webapi.get_user(user_id)

            # معالجة البيانات مع التحقق من وجودها
            number_of_followers = getattr(detailed_user_info.user, 'num_followers', 0) or 0
            number_of_friends = getattr(detailed_user_info.user, 'num_friends', 0) or 0
            number_of_following = getattr(detailed_user_info.user, 'num_following', 0) or 0
            country_code = getattr(detailed_user_info.user, 'country_code', None) or "غير محدد"
            bio = getattr(detailed_user_info.user, 'bio', None) or "لا يوجد بايو"

            # معالجة تاريخ الانضمام
            joined_at_obj = getattr(detailed_user_info.user, 'joined_at', None)
            if joined_at_obj:
                try:
                    joined_at = joined_at_obj.strftime("%d/%m/%Y %H:%M:%S")
                    joined_date = joined_at_obj.date()
                    today = datetime.now().date()
                    days_played = (today - joined_date).days
                except:
                    joined_at = "غير محدد"
                    days_played = 0
            else:
                joined_at = "غير محدد"
                days_played = 0

            # معالجة آخر دخول
            last_online_obj = getattr(detailed_user_info.user, 'last_online_in', None)
            if last_online_obj:
                try:
                    last_login = last_online_obj.strftime("%d/%m/%Y %H:%M:%S")
                except:
                    last_login = "غير محدد"
            else:
                last_login = "غير محدد"

            # إرسال المعلومات على مراحل
            await self.highrise.chat(self.format_bot_message(f"📋 معلومات المستخدم @{target_username}"))
            await asyncio.sleep(0.5)

            await self.highrise.chat(self.format_bot_message(f"👥 المتابعين: {number_of_followers:,}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👫 الأصدقاء: {number_of_friends:,}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"➡️ يتابع: {number_of_following:,}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🌎 البلد: {country_code}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"📅 انضم منذ: {joined_at}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🎮 أيام اللعب: {days_played}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🕐 آخر دخول: {last_login}"))
            await asyncio.sleep(0.3)

            # تقسيم البايو إذا كان طويلاً
            if len(bio) > 80:
                await self.highrise.chat(self.format_bot_message(f"📝 البايو:"))
                await asyncio.sleep(0.3)
                await self.highrise.chat(self.format_bot_message(f"{bio}"))
            else:
                await self.highrise.chat(self.format_bot_message(f"📝 البايو: {bio}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message(f"❌ خطأ في جلب معلومات المستخدم: {str(e)}"))
            print(f"Error in userinfo: {e}")

    async def handle_question_command(self, user: User):
        """معالج أمر طرح سؤال"""
        try:
            # التحقق من وجود سؤال نشط
            if self.question_active:
                await self.highrise.chat(self.format_bot_message("⚠️ يوجد سؤال نشط حالياً! انتظر حتى ينتهي أو يتم إلغاؤه"))
                return

            # الحصول على سؤال عشوائي
            question_data = get_random_question()
            self.current_question = question_data
            self.question_active = True
            self.first_correct_answer = None

            # طرح السؤال
            await self.highrise.chat(self.format_bot_message("❓ ═══ سؤال جديد ═══"))
            await asyncio.sleep(1)
            await self.highrise.chat(self.format_bot_message(f"🤔 {question_data['question']}"))
            await asyncio.sleep(1)
            await self.highrise.chat(self.format_bot_message("⏱️ لديكم 30 ثانية للإجابة!"))
            await self.highrise.chat(self.format_bot_message("🏃‍♂️ أول إجابة صحيحة تفوز!"))

            # بدء مؤقت 30 ثانية
            self.question_task = asyncio.create_task(self.question_timer())

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في طرح السؤال"))
            print(f"خطأ في أمر السؤال: {e}")
            self.question_active = False

    async def handle_stop_question_command(self, user: User):
        """معالج أمر إيقاف السؤال"""
        if self.question_active:
            self.question_active = False
            if self.question_task:
                self.question_task.cancel()
                self.question_task = None

            await self.highrise.chat(self.format_bot_message(f"⏹️ تم إلغاء السؤال بواسطة @{user.username}"))
            self.current_question = None
            self.first_correct_answer = None
        else:
            await self.highrise.chat(self.format_bot_message("ℹ️ لا يوجد سؤال نشط حالياً"))

    async def question_timer(self):
        """مؤقت السؤال - 30 ثانية"""
        try:
            await asyncio.sleep(30)  # انتظار 30 ثانية

            if self.question_active:  # التحقق من أن السؤال ما زال نشطاً
                self.question_active = False

                if self.first_correct_answer is None:
                    # لم يجب أحد بشكل صحيح
                    await self.highrise.chat(self.format_bot_message("⏰ انتهى الوقت!"))
                    await asyncio.sleep(1)
                    await self.highrise.chat(self.format_bot_message(f"✅ الإجابة الصحيحة كانت: {self.current_question['answer']}"))
                    await self.highrise.chat(self.format_bot_message("🤷‍♂️ لم يجب أحد بشكل صحيح هذه المرة!"))

                # إعادة تعيين المتغيرات
                self.current_question = None
                self.first_correct_answer = None
                self.question_task = None

        except asyncio.CancelledError:
            # تم إلغاء المؤقت
            pass
        except Exception as e:
            print(f"خطأ في مؤقت السؤال: {e}")

    async def check_user_answer(self, user: User, message: str):
        """فحص إجابة المستخدم"""
        try:
            if not self.question_active or not self.current_question:
                return

            # التحقق من أن المستخدم لم يجب بشكل صحيح من قبل
            if self.first_correct_answer is not None:
                return

            # فحص الإجابة
            is_correct = check_answer(
                message,
                self.current_question['answer'],
                self.current_question['alternatives']
            )

            if is_correct:
                # إجابة صحيحة!
                self.first_correct_answer = user.username
                self.question_active = False

                # إيقاف المؤقت
                if self.question_task:
                    self.question_task.cancel()
                    self.question_task = None

                # الاحتفال بالفائز
                praise = get_praise_message()
                await self.highrise.chat(self.format_bot_message(f"🎉 {praise}"))
                await asyncio.sleep(0.5)
                await self.highrise.chat(self.format_bot_message(f"🏆 @{user.username} أجاب أولاً بشكل صحيح!"))
                await asyncio.sleep(0.5)
                await self.highrise.chat(self.format_bot_message(f"✅ الإجابة: {self.current_question['answer']}"))
                await asyncio.sleep(0.5)
                await self.highrise.chat(self.format_bot_message(f"🌟 مبروك @{user.username}! أنت بطل الأسئلة! 👑"))

                # إرسال حركة احتفالية للفائز
                try:
                    celebration_emotes = ["emote-celebrate", "emote-happy", "dance-breakdance", "emote-clapping"]
                    selected_emote = random.choice(celebration_emotes)
                    await self.highrise.send_emote(selected_emote, user.id)
                except Exception as emote_error:
                    print(f"خطأ في إرسال حركة الاحتفال: {emote_error}")

                # إعادة تعيين المتغيرات
                self.current_question = None

        except Exception as e:
            print(f"خطأ في فحص إجابة المستخدم: {e}")

    async def handle_compatibility_command(self, user: User, message: str):
        """معالج أمر التوافق بين شخصين"""
        try:
            # استخراج أسماء المستخدمين من الرسالة
            parts = message.split("@")
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: توافق @اسم1 @اسم2"))
                return

            username1 = parts[1].strip().split()[0]
            username2 = parts[2].strip()

            # الحصول على معلومات المستخدمين
            room_users = await self.highrise.get_room_users()
            user1_data = None
            user2_data = None

            for u_obj, pos in room_users.content:
                if u_obj.username.lower() == username1.lower():
                    user1_data = (u_obj, pos)
                elif u_obj.username.lower() == username2.lower():
                    user2_data = (u_obj, pos)

            if not user1_data:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{username1} غير موجود في الغرفة"))
                return
            if not user2_data:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{username2} غير موجود في الغرفة"))
                return

            # حساب التوافق
            compatibility_percentage = calculate_compatibility(user1_data[1], user2_data[1])
            report = generate_compatibility_report(username1, username2, compatibility_percentage)

            # عرض النتائج
            await self.display_compatibility_results(username1, username2, report)

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في حساب التوافق"))
            print(f"خطأ في أمر التوافق: {e}")

    async def handle_my_compatibility_command(self, user: User, message: str):
        """معالج أمر توافقي مع شخص آخر"""
        try:
            # استخراج اسم المستخدم المستهدف
            parts = message.split("@")
            if len(parts) != 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: توافقي مع @اسم_المستخدم"))
                return

            target_username = parts[1].strip()

            # الحصول على معلومات المستخدمين
            room_users = await self.highrise.get_room_users()
            user_data = None
            target_data = None

            for u_obj, pos in room_users.content:
                if u_obj.id == user.id:
                    user_data = (u_obj, pos)
                elif u_obj.username.lower() == target_username.lower():
                    target_data = (u_obj, pos)

            if not target_data:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
                return

            # حساب التوافق
            compatibility_percentage = calculate_compatibility(user_data[1], target_data[1])
            report = generate_compatibility_report(user.username, target_username, compatibility_percentage)

            # عرض النتائج مع إضافة تشويق
            await self.display_compatibility_results(user.username, target_username, report)

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في حساب التوافق"))
            print(f"خطأ في أمر توافقي مع: {e}")

    async def handle_random_compatibility_command(self, user: User):
        """معالج أمر التوافق العشوائي"""
        try:
            room_users = await self.highrise.get_room_users()
            users_list = [(u_obj, pos) for u_obj, pos in room_users.content]

            if len(users_list) < 2:
                await self.highrise.chat(self.format_bot_message("❌ يجب وجود مستخدمين على الأقل في الغرفة"))
                return

            # اختيار مستخدمين عشوائيين
            import random
            selected_users = random.sample(users_list, 2)
            user1_data, user2_data = selected_users

            # حساب التوافق
            compatibility_percentage = calculate_compatibility(user1_data[1], user2_data[1])
            report = generate_compatibility_report(user1_data[0].username, user2_data[0].username, compatibility_percentage)

            # عرض النتائج مع إضافة تشويق
            await self.highrise.chat(self.format_bot_message("🎲 اختيار عشوائي للتوافق..."))
            await asyncio.sleep(1)
            await self.highrise.chat(self.format_bot_message("🔮 جاري البحث عن أفضل ثنائي..."))
            await asyncio.sleep(1)
            await self.display_compatibility_results(user1_data[0].username, user2_data[0].username, report)

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في التوافق العشوائي"))
            print(f"خطأ في التوافق العشوائي: {e}")

    async def display_compatibility_results(self, username1: str, username2: str, report: dict):
        """عرض نتائج التوافق بشكل جميل"""
        try:
            # عنوان التقرير
            await self.highrise.chat(self.format_bot_message("💕 ═══ تقرير التوافق ═══"))
            await asyncio.sleep(1)

            # أسماء المستخدمين
            await self.highrise.chat(self.format_bot_message(f"👥 المشاركان: @{username1} ❤️ @{username2}"))
            await asyncio.sleep(1)

            # النسبة مع شريط التقدم
            percentage = report['percentage']
            progress_bar = self.create_progress_bar(percentage)
            await self.highrise.chat(self.format_bot_message(f"📊 نسبة التوافق: {percentage}%"))
            await self.highrise.chat(self.format_bot_message(f"{progress_bar}"))
            await asyncio.sleep(1)

            # الرسالة الرئيسية
            await self.highrise.chat(self.format_bot_message(report['message']))
            await asyncio.sleep(1)

            # العناصر المؤثرة
            elements_text = " | ".join(report['elements'])
            await self.highrise.chat(self.format_bot_message(f"⭐ العناصر المؤثرة: {elements_text}"))
            await asyncio.sleep(1)

            # النصيحة
            await self.highrise.chat(self.format_bot_message(report['advice']))
            await asyncio.sleep(1)

            # خط الختام
            await self.highrise.chat(self.format_bot_message("════════════════════════════"))

        except Exception as e:
            print(f"خطأ في عرض نتائج التوافق: {e}")

    def create_progress_bar(self, percentage: float) -> str:
        """إنشاء شريط تقدم بصري للنسبة"""
        try:
            # تحديد عدد النجوم بناءً على النسبة
            stars = int(percentage / 10)
            empty = 10 - stars

            # إنشاء الشريط
            filled_part = "🌟" * stars
            empty_part = "⚪" * empty

            return f"[{filled_part}{empty_part}]"

        except Exception:
            return "[🌟🌟🌟🌟🌟⚪⚪⚪⚪⚪]"

    async def handle_enable_double_click_teleport(self, user: User):
        """معالج تفعيل نظام التليبورت المزدوج"""
        self.double_click_teleport_enabled = True
        await self.highrise.chat(self.format_bot_message(f"✅ تم تفعيل نظام التليبورت السريع بواسطة @{user.username}"))
        await self.highrise.chat(self.format_bot_message("⚡ الآن يمكن للمستخدمين المصرح لهم استخدام الضغط المزدوج للتليبورت!"))

    async def handle_disable_double_click_teleport(self, user: User):
        """معالج إيقاف نظام التليبورت المزدوج"""
        self.double_click_teleport_enabled = False
        # مسح جميع الضغطات المسجلة
        self.user_clicks.clear()
        await self.highrise.chat(self.format_bot_message(f"❌ تم إيقاف نظام التليبورت السريع بواسطة @{user.username}"))
        await self.highrise.chat(self.format_bot_message("🔒 تم إيقاف خاصية الضغط المزدوج للتليبورت"))

    async def handle_teleport_status(self, user: User):
        """معالج عرض حالة نظام التليبورت"""
        status = "مفعل" if self.double_click_teleport_enabled else "معطل"
        active_users = len(self.user_clicks)

        await self.highrise.chat(self.format_bot_message("⚡ ═══ حالة نظام التليبورت السريع ═══"))
        await self.highrise.chat(self.format_bot_message(f"📊 الحالة: {status}"))
        await self.highrise.chat(self.format_bot_message(f"👥 المستخدمون النشطون: {active_users}"))
        await self.highrise.chat(self.format_bot_message(f"⏱️ مهلة الضغط المزدوج: {self.double_click_timeout} ثانية"))
        await self.highrise.chat(self.format_bot_message(f"📏 المسافة المسموحة: {self.teleport_distance_threshold} وحدة"))

        if await self.is_double_click_teleport_allowed(user):
            await self.highrise.chat(self.format_bot_message("🎯 أنت مؤهل لاستخدام التليبورت السريع!"))
        else:
            await self.highrise.chat(self.format_bot_message("❌ أنت غير مؤهل لاستخدام التليبورت السريع"))

    async def handle_return_home_command(self, user: User):
        """معالج أمر إرجاع البوتة لمكانها"""
        try:
            home_position = Position(17.0, 0.0, 22.5)
            await self.highrise.teleport(self.highrise.my_id, home_position)
            await self.highrise.chat(self.format_bot_message(f"🏠 تم إرجاع البوتة ليان لمكانها الأصلي بأمر من @{user.username}"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ فشل في إرجاع البوتة لمكانها"))
            print(f"خطأ في إرجاع البوتة: {e}")

    async def handle_attack_command(self, user: User, message: str):
        """معالج أمر اقتلي - نظام القتل"""
        try:
            # استخراج اسم الهدف
            if message.startswith("ليان اقتلي @"):
                target_username = message.split("@")[1].strip()
            else:
                target_username = message.split("@")[1].strip()

            # التحقق من أن الهدف ليس 1Sweetei1
            if target_username.lower() == "1Sweetei1":
                await self.highrise.chat(self.format_bot_message("⛔ لا يمكنني مهاجمة صانعي!"))
                return

            # التحقق من وجود هجوم نشط بالفعل
            if self.attack_mode:
                await self.highrise.chat(self.format_bot_message(f"⚔️ أنا بالفعل في وضع القتال مع @{self.attack_target_username}!"))
                await self.highrise.chat(self.format_bot_message("🛑 استخدم 'ايقاف الهجوم' لإيقاف الهجوم الحالي أولاً"))
                return

            # البحث عن الهدف في الغرفة
            room_users = await self.highrise.get_room_users()
            target_user = None
            for u_obj, pos in room_users.content:
                if u_obj.username.lower() == target_username.lower():
                    target_user = u_obj
                    break

            if not target_user:
                await self.highrise.chat(self.format_bot_message(f"💨 يبدو أن الهدف @{target_username} هرب من حدود نطاقي"))
                return

            # تفعيل وضع الهجوم
            self.attack_mode = True
            self.attack_target = target_user
            self.attack_target_username = target_username

            # رسالة تأكيد
            await self.highrise.chat(self.format_bot_message("⚔️ تم تشغيل وضعية القتل"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🎯 الهدف: @{target_username}"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message("💥 بدأ الهجوم!"))

            # بدء مهمة الهجوم
            self.attack_task = asyncio.create_task(self.execute_attack_sequence())

        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: اقتلي @اسم_المستخدم"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في بدء الهجوم"))
            print(f"خطأ في أمر الهجوم: {e}")

    async def handle_stop_attack_command(self, user: User):
        """معالج أمر إيقاف الهجوم"""
        if not self.attack_mode:
            await self.highrise.chat(self.format_bot_message("ℹ️ لا يوجد هجوم نشط حالياً"))
            return

        # إيقاف الهجوم
        self.attack_mode = False
        if self.attack_task:
            self.attack_task.cancel()
            self.attack_task = None

        # تحرير الهدف المجمد
        if self.attack_target and self.attack_target.id in self.position_tasks:
            tasks = self.position_tasks.pop(self.attack_target.id, [])
            for task in tasks:
                task.cancel()

        await self.highrise.chat(self.format_bot_message(f"🛑 تم إيقاف الهجوم على @{self.attack_target_username} بأمر من @{user.username}"))
        await self.highrise.chat(self.format_bot_message("😤 سأتذكر هذا..."))

        # إعادة تعيين المتغيرات
        self.attack_target = None
        self.attack_target_username = None

    async def execute_attack_sequence(self):
        """تنفيذ تسلسل الهجوم - جولة واحدة فقط"""
        try:
            # البحث عن الهدف الحالي
            room_users = await self.highrise.get_room_users()
            target_found = False
            target_position = None

            for u_obj, pos in room_users.content:
                if u_obj.id == self.attack_target.id:
                    target_found = True
                    target_position = pos
                    break

            if not target_found:
                await self.highrise.chat(self.format_bot_message(f"💨 الهدف @{self.attack_target_username} هرب من الغرفة!"))
                return

            # تجميد الهدف أولاً
            await self.freeze_target_for_attack()
            await asyncio.sleep(1)

            # الوقوف أمام الهدف مباشرة
            attack_position = Position(
                target_position.x,
                target_position.y,
                target_position.z + 2.0,  # الوقوف أمام الهدف مباشرة
                target_position.facing
            )
            await self.highrise.teleport(self.highrise.my_id, attack_position)
            await asyncio.sleep(0.5)

            # تنفيذ سلسلة هجمات متتالية
            await self.perform_continuous_attacks()

            # جعل الهدف يسقط مغمى عليه
            await self.make_target_faint_realistic()

            # رسالة انتهاء الهجوم
            await self.highrise.chat(self.format_bot_message(f"💀 @{self.attack_target_username} تم القضاء عليه! ✨"))
            
        except asyncio.CancelledError:
            print("تم إلغاء مهمة الهجوم")
        except Exception as e:
            print(f"خطأ في تسلسل الهجوم: {e}")
            await self.highrise.chat(self.format_bot_message("💥 حدث خطأ أثناء الهجوم!"))
        finally:
            # تنظيف حالة الهجوم تلقائياً بعد الانتهاء
            await asyncio.sleep(3)  # انتظار 3 ثوان ثم إيقاف الهجوم تلقائياً
            self.attack_mode = False
            if self.attack_target and self.attack_target.id in self.position_tasks:
                tasks = self.position_tasks.pop(self.attack_target.id, [])
                for task in tasks:
                    task.cancel()
            self.attack_target = None
            self.attack_target_username = None
            self.attack_task = None

    async def freeze_target_for_attack(self):
        """تجميد الهدف أثناء الهجوم"""
        if not self.attack_target:
            return

        try:
            # الحصول على موقع الهدف الحالي
            room_users = await self.highrise.get_room_users()
            target_position = None

            for u_obj, pos in room_users.content:
                if u_obj.id == self.attack_target.id:
                    target_position = pos
                    break

            if target_position:
                # إيقاف أي تجميد سابق
                if self.attack_target.id in self.position_tasks:
                    tasks = self.position_tasks.pop(self.attack_target.id, [])
                    for task in tasks:
                        task.cancel()

                # بدء تجميد جديد
                freeze_task = asyncio.create_task(self.freeze_user_position(self.attack_target, target_position))

                if self.attack_target.id not in self.position_tasks:
                    self.position_tasks[self.attack_target.id] = []
                self.position_tasks[self.attack_target.id].append(freeze_task)

                await self.highrise.chat(self.format_bot_message(f"🧊 تم تجميد @{self.attack_target_username} للهجوم!"))

        except Exception as e:
            print(f"خطأ في تجميد الهدف: {e}")

    async def perform_continuous_attacks(self):
        """تنفيذ هجمات متتالية واقعية"""
        try:
            # 3 هجمات متتالية
            for i in range(3):
                # اختيار حركة قتالية
                attack_emote = random.choice(self.attack_emotes)
                
                # تنفيذ الحركة القتالية
                await self.highrise.send_emote(attack_emote, self.highrise.my_id)
                
                # رسائل القتال المتنوعة
                attack_messages = [
                    f"💥 ضربة قوية رقم {i+1} على @{self.attack_target_username}!",
                    f"🥊 لكمة مدمرة لـ @{self.attack_target_username}!",
                    f"⚡ هجمة سريعة على @{self.attack_target_username}!",
                    f"💢 ضربة مؤلمة لـ @{self.attack_target_username}!"
                ]
                
                selected_message = random.choice(attack_messages)
                await self.highrise.chat(self.format_bot_message(selected_message))
                
                # انتظار قصير بين الضربات
                await asyncio.sleep(1.5)

        except Exception as e:
            print(f"خطأ في الهجمات المتتالية: {e}")

    async def make_target_faint_realistic(self):
        """جعل الهدف يسقط مغمى عليه بشكل واقعي"""
        try:
            if not self.attack_target:
                return

            # تطبيق حركة Faint أولاً
            await self.highrise.send_emote("sit-relaxed", self.attack_target.id)
            await self.highrise.chat(self.format_bot_message(f"😵 @{self.attack_target_username} يترنح من الضربات!"))
            await asyncio.sleep(2.0)
            
            # ثم FaintDrop (محاكاة السقوط)
            await self.highrise.send_emote("emote-sad", self.attack_target.id)
            await self.highrise.chat(self.format_bot_message(f"💫 @{self.attack_target_username} يسقط على الأرض مغمى عليه!"))
            await asyncio.sleep(1.5)
            
            # حركة نهائية للإغماء الكامل
            await self.highrise.send_emote("dance-weird", self.attack_target.id)
            await self.highrise.chat(self.format_bot_message(f"🤕 @{self.attack_target_username} مغمى عليه تماماً!"))

        except Exception as e:
            print(f"خطأ في حركة الإغماء الواقعية: {e}")

    async def handle_bot_status_command(self, user: User):
        """معالج أمر فحص حالة البوت"""
        try:
            # حالة التتبع
            following_status = "🟢 متاح" if not self.following_task else f"🔴 يتبع @{self.following_username}"

            # حالة الهجوم
            attack_status = "🟢 سلمي" if not self.attack_mode else f"🔴 في قتال مع @{self.attack_target_username}"

            # حالة الذكاء الاصطناعي المحلي
            ai_status = "🟢 نشط ويتعلم" if self.ai_learning_mode and ai_brain else "🔴 معطل"
            if ai_brain and not self.ai_learning_mode:
                ai_status = "🟡 متاح لكن معطل"

            # حالة الأسئلة
            question_status = "🟢 نشط" if self.question_active else "🔴 متوقف"

            # حالة floss
            floss_status = "🟢 نشط" if self.floss_looping else "🔴 متوقف"

            # عدد المستخدمين النشطين
            active_emotes = len(self.user_emote_loops)
            active_swings = len(self.swing_tasks)

            await self.highrise.chat(self.format_bot_message("🤖 ═══ حالة البوتة ليان ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"👀 التتبع: {following_status}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"⚔️ وضع القتال: {attack_status}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🧠 الذكاء المحلي: {ai_status}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"❓ الأسئلة: {question_status}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🕺 Floss: {floss_status}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🎭 حركات نشطة: {active_emotes}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🎢 أرجحات نشطة: {active_swings}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message("✅ البوت يعمل بشكل طبيعي!"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في فحص الحالة"))
            print(f"خطأ في فحص حالة البوت: {e}")

    async def handle_enable_ai_learning(self, user: User):
        """معالج تفعيل التعلم الذكي"""
        self.ai_learning_mode = True
        await self.highrise.chat(self.format_bot_message(f"🧠 تم تفعيل نظام التعلم الذكي بواسطة @{user.username}!"))
        await self.highrise.chat(self.format_bot_message("✨ ليان الآن تتعلم من كل تفاعل وتطور ذكاءها!"))

    async def handle_disable_ai_learning(self, user: User):
        """معالج إيقاف التعلم الذكي"""
        self.ai_learning_mode = False
        await self.highrise.chat(self.format_bot_message(f"⏹️ تم إيقاف نظام التعلم الذكي بواسطة @{user.username}"))
        await self.highrise.chat(self.format_bot_message("🔄 العودة للردود التقليدية فقط"))

    async def handle_teach_ai(self, user: User, message: str):
        """معالج تعليم الذكاء الاصطناعي معلومات جديدة"""
        try:
            # استخراج المعلومة الجديدة
            teaching_content = message[4:].strip()  # إزالة "علم "
            if not teaching_content:
                await self.highrise.chat(self.format_bot_message("❌ اكتب المعلومة التي تريد تعليمها لليان"))
                await self.highrise.chat(self.format_bot_message("💡 مثال: علم الطعام الإيطالي لذيذ جداً"))
                return

            if ai_brain:
                # تحليل وحفظ المعلومة الجديدة
                ai_brain.learn_custom_knowledge(user.username, teaching_content)
                await self.highrise.chat(self.format_bot_message(f"🎓 شكراً @{user.username}! تعلمت معلومة جديدة:"))
                await self.highrise.chat(self.format_bot_message(f"📚 {teaching_content}"))
                await self.highrise.chat(self.format_bot_message("✨ سأتذكر هذا وأستخدمه في محادثاتي!"))
            else:
                await self.highrise.chat(self.format_bot_message("❌ نظام التعلم غير متاح حالياً"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في التعلم"))
            print(f"خطأ في تعليم الذكاء: {e}")

    async def handle_update_ai_knowledge(self, user: User):
        """معالج تحديث قاعدة المعرفة"""
        try:
            if ai_brain:
                # تحديث وحفظ قاعدة المعرفة
                ai_brain.save_ai_data()

                # إحصائيات التعلم
                total_users = len(ai_brain.user_preferences)
                total_conversations = sum(len(conv) for conv in ai_brain.conversation_memory.values())

                await self.highrise.chat(self.format_bot_message(f"🔄 تم تحديث قاعدة المعرفة بواسطة @{user.username}"))
                await self.highrise.chat(self.format_bot_message(f"👥 البيانات المحفوظة: {total_users} مستخدم"))
                await self.highrise.chat(self.format_bot_message(f"💬 المحادثات المحفوظة: {total_conversations} رسالة"))
                await self.highrise.chat(self.format_bot_message("✅ النظام محدث ومحسن!"))
            else:
                await self.highrise.chat(self.format_bot_message("❌ نظام الذكاء غير متاح حالياً"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ حدث خطأ في التحديث"))
            print(f"خطأ في تحديث المعرفة: {e}")

    async def handle_ai_status(self, user: User):
        """معالج عرض حالة الذكاء الاصطناعي"""
        try:
            from ai_brain import ai_brain

            # إحصائيات عامة
            total_users = len(ai_brain.user_preferences)
            total_conversations = sum(len(conv) for conv in ai_brain.conversation_memory.values())

            await self.highrise.chat(self.format_bot_message("🧠 ═══ حالة نظام الذكاء الاصطناعي ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"👥 المستخدمون المسجلون: {total_users}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"💬 إجمالي المحادثات: {total_conversations}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message("✅ النظام يعمل بكفاءة عالية!"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الذكاء الاصطناعي غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض حالة الذكاء الاصطناعي"))
            print(f"خطأ في حالة الذكاء الاصطناعي: {e}")

    async def handle_ai_user_stats(self, user: User, message: str):
        """معالج عرض إحصائيات مستخدم معين"""
        try:
            from ai_brain import ai_brain

            # استخراج اسم المستخدم
            parts = message.split()
            if len(parts) < 3:
                await self.highrise.chat(self.format_bot_message("❌ استخدم: ذكاء احصائيات @اسم_المستخدم"))
                return

            target_username = parts[2].replace("@", "")
            stats = ai_brain.get_user_stats(target_username)

            if not stats:
                await self.highrise.chat(self.format_bot_message(f"📊 لا توجد بيانات عن @{target_username} بعد"))
                return

            await self.highrise.chat(self.format_bot_message(f"📊 ═══ إحصائيات @{target_username} ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🔢 عدد التفاعلات: {stats['interactions']}"))
            await asyncio.sleep(0.3)

            if stats['personality']:
                personality = ", ".join(stats['personality'])
                await self.highrise.chat(self.format_bot_message(f"🎭 الشخصية: {personality}"))
                await asyncio.sleep(0.3)

            if stats['favorite_topics']:
                topics = list(stats['favorite_topics'].keys())
                await self.highrise.chat(self.format_bot_message(f"📚 المواضيع المفضلة: {', '.join(topics[:3])}"))
                await asyncio.sleep(0.3)

            await self.highrise.chat(self.format_bot_message(f"⏰ آخر ظهور: {stats['last_seen'][:10]}"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الذكاء الاصطناعي غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض الإحصائيات"))
            print(f"خطأ في إحصائيات المستخدم: {e}")

    async def handle_ai_my_stats(self, user: User):
        """معالج عرض إحصائيات المستخدم الحالي"""
        try:
            from ai_brain import ai_brain

            stats = ai_brain.get_user_stats(user.username)

            if not stats:
                await self.highrise.chat(self.format_bot_message(f"📊 لا توجد بيانات عنك بعد يا @{user.username}!"))
                await self.highrise.chat(self.format_bot_message("💬 تفاعل أكثر وسأتعلم شخصيتك! 😊"))
                return

            await self.highrise.chat(self.format_bot_message(f"📊 ═══ إحصائياتك يا @{user.username} ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🔢 تفاعلت معي {stats['interactions']} مرة"))
            await asyncio.sleep(0.3)

            if stats['personality']:
                personality = ", ".join(stats['personality'])
                await self.highrise.chat(self.format_bot_message(f"🎭 شخصيتك: {personality}"))
                await asyncio.sleep(0.3)

            if stats['favorite_topics']:
                topics = list(stats['favorite_topics'].keys())
                await self.highrise.chat(self.format_bot_message(f"📚 تحب الكلام عن: {', '.join(topics[:3])}"))
                await asyncio.sleep(0.3)

            # رسالة شخصية
            if stats['interactions'] > 10:
                await self.highrise.chat(self.format_bot_message("❤️ أنت من أصدقائي المقربين!"))
            elif stats['interactions'] > 5:
                await self.highrise.chat(self.format_bot_message("😊 أحب التفاعل معك!"))
            else:
                await self.highrise.chat(self.format_bot_message("🌟 تفاعل أكثر وسنصبح أصدقاء مقربين!"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض إحصائياتك"))
            print(f"خطأ في إحصائيات المستخدم الحالي: {e}")

    async def handle_ai_analysis(self, user: User):
        """معالج تحليل شامل للمستخدمين (للمديرين فقط)"""
        try:
            from ai_brain import ai_brain

            if not ai_brain.user_preferences:
                await self.highrise.chat(self.format_bot_message("📊 لا توجد بيانات للتحليل بعد"))
                return

            # تحليل عام
            total_users = len(ai_brain.user_preferences)
            active_users = sum(1 for data in ai_brain.user_preferences.values()
                             if data.get('interaction_count', 0) > 5)

            # تحليل الشخصيات
            all_traits = []
            for data in ai_brain.user_preferences.values():
                all_traits.extend(data.get('personality_traits', []))

            trait_counts = {}
            for trait in all_traits:
                trait_counts[trait] = trait_counts.get(trait, 0) + 1

            # أكثر المواضيع شيوعاً
            all_topics = []
            for data in ai_brain.user_preferences.values():
                all_topics.extend(data.get('favorite_topics', {}).keys())

            topic_counts = {}
            for topic in all_topics:
                topic_counts[topic] = topic_counts.get(topic, 0) + 1

            await self.highrise.chat(self.format_bot_message("🔍 ═══ تحليل شامل للمستخدمين ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"👥 إجمالي المستخدمين: {total_users}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🔥 المستخدمون النشطون: {active_users}"))
            await asyncio.sleep(0.3)

            if trait_counts:
                top_trait = max(trait_counts, key=trait_counts.get)
                await self.highrise.chat(self.format_bot_message(f"🎭 أكثر شخصية: {top_trait} ({trait_counts[top_trait]} مستخدم)"))
                await asyncio.sleep(0.3)

            if topic_counts:
                top_topic = max(topic_counts, key=topic_counts.get)
                await self.highrise.chat(self.format_bot_message(f"📚 أكثر موضوع شيوعاً: {top_topic} ({topic_counts[top_topic]} مرة)"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الذكاء الاصطناعي غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في التحليل الشامل"))
            print(f"خطأ في التحليل الشامل: {e}")

    async def handle_add_custom_response(self, user: User, message: str):
        """معالج إضافة رد مخصص"""
        try:
            from response_manager import response_manager

            # تحليل الأمر: اضف رد "تريجر" "رد" [فئة]
            parts = message.split('"')
            if len(parts) < 4:
                await self.highrise.chat('❌ تنسيق خاطئ! استخدم: اضف رد "كلمة_التريجر" "الرد" [فئة]')
                await self.highrise.chat('💡 مثال: اضف رد "صباح الخير" "صباح النور حبيبي! ☀️" تحية')
                return

            trigger = parts[1].strip()
            response = parts[3].strip()

            # البحث عن الفئة (اختيارية)
            category = "عام"
            remaining_text = parts[4].strip() if len(parts) > 4 else ""
            if remaining_text:
                category = remaining_text.strip()

            # إضافة الرد
            if response_manager.add_response(trigger, response, category):
                await self.highrise.chat(self.format_bot_message(f"✅ تم إضافة رد جديد بواسطة @{user.username}"))
                await self.highrise.chat(self.format_bot_message(f"🔑 التريجر: {trigger}"))
                await self.highrise.chat(self.format_bot_message(f"💬 الرد: {response}"))
                await self.highrise.chat(self.format_bot_message(f"📂 الفئة: {category}"))
            else:
                await self.highrise.chat(self.format_bot_message("❌ فشل في إضافة الرد"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الردود المخصصة غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في إضافة الرد"))
            print(f"خطأ في إضافة رد مخصص: {e}")

    async def handle_remove_custom_response(self, user: User, message: str):
        """معالج حذف رد مخصص"""
        try:
            from response_manager import response_manager

            # تحليل الأمر: احذف رد "تريجر" ["رد_محدد"]
            parts = message.split('"')
            if len(parts) < 2:
                await self.highrise.chat('❌ تنسيق خاطئ! استخدم: احذف رد "كلمة_التريجر"')
                await self.highrise.chat('💡 أو: احذف رد "كلمة_التريجر" "رد_محدد"')
                return

            trigger = parts[1].strip()
            specific_response = parts[3].strip() if len(parts) > 3 else None

            if response_manager.remove_response(trigger, specific_response):
                await self.highrise.chat(self.format_bot_message(f"✅ تم حذف الرد بواسطة @{user.username}"))
                await self.highrise.chat(self.format_bot_message(f"🔑 التريجر: {trigger}"))
                if specific_response:
                    await self.highrise.chat(self.format_bot_message(f"💬 الرد المحذوف: {specific_response}"))
                else:
                    await self.highrise.chat(self.format_bot_message("🗑️ تم حذف جميع ردود هذا التريجر"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ التريجر '{trigger}' غير موجود"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الردود المخصصة غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في حذف الرد"))
            print(f"خطأ في حذف رد مخصص: {e}")

    async def handle_show_custom_responses(self, user: User):
        """معالج عرض الردود المخصصة"""
        try:
            from response_manager import response_manager

            triggers = response_manager.list_triggers()
            if not triggers:
                await self.highrise.chat(self.format_bot_message("📝 لا توجد ردود مخصصة بعد"))
                await self.highrise.chat('💡 استخدم: اضف رد "تريجر" "رد" لإضافة رد جديد')
                return

            await self.highrise.chat(self.format_bot_message("📋 ═══ الردود المخصصة ═══"))
            await asyncio.sleep(0.5)

            # عرض التريجرز مع عدد الردود
            for i in range(0, len(triggers), 5):
                chunk = triggers[i:i+5]
                response_text = ""
                for trigger in chunk:
                    responses_count = len(response_manager.get_trigger_responses(trigger))
                    response_text += f"• {trigger} ({responses_count} رد)\n"

                await self.highrise.chat(self.format_bot_message(response_text.strip()))
                await asyncio.sleep(0.8)

            await self.highrise.chat(self.format_bot_message(f"📊 إجمالي: {len(triggers)} تريجر"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الردود المخصصة غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض الردود"))
            print(f"خطأ في عرض الردود المخصصة: {e}")

    async def handle_show_category_responses(self, user: User, message: str):
        """معالج عرض ردود فئة معينة"""
        try:
            from response_manager import response_manager

            # استخراج اسم الفئة
            category = message.replace("ردود فئة ", "").strip()

            triggers = response_manager.list_triggers(category)
            if not triggers:
                categories = response_manager.get_categories()
                await self.highrise.chat(self.format_bot_message(f"❌ الفئة '{category}' فارغة أو غير موجودة"))
                await self.highrise.chat(self.format_bot_message(f"📂 الفئات المتاحة: {', '.join(categories)}"))
                return

            await self.highrise.chat(self.format_bot_message(f"📂 ═══ ردود فئة {category} ═══"))
            await asyncio.sleep(0.5)

            for i in range(0, len(triggers), 4):
                chunk = triggers[i:i+4]
                chunk_text = "\n".join([f"• {trigger}" for trigger in chunk])
                await self.highrise.chat(self.format_bot_message(chunk_text))
                await asyncio.sleep(0.8)

            await self.highrise.chat(self.format_bot_message(f"📊 إجمالي: {len(triggers)} تريجر في هذه الفئة"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الردود المخصصة غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض ردود الفئة"))
            print(f"خطأ في عرض ردود الفئة: {e}")

    async def handle_response_stats(self, user: User):
        """معالج إحصائيات الردود المخصصة"""
        try:
            from response_manager import response_manager

            stats = response_manager.get_stats()
            if not stats:
                await self.highrise.chat(self.format_bot_message("📊 لا توجد إحصائيات متاحة"))
                return

            await self.highrise.chat(self.format_bot_message("📊 ═══ إحصائيات الردود المخصصة ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🔑 إجمالي التريجرز: {stats.get('total_triggers', 0)}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"💬 إجمالي الردود: {stats.get('total_responses', 0)}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👥 المستخدمون المخصصون: {stats.get('user_specific_users', 0)}"))
            await asyncio.sleep(0.3)

            # إحصائيات الفئات
            await self.highrise.chat(self.format_bot_message("📂 إحصائيات الفئات:"))
            for category, count in stats.get('categories', {}).items():
                await self.highrise.chat(self.format_bot_message(f"  • {category}: {count} تريجر"))
                await asyncio.sleep(0.2)

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الردود المخصصة غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض الإحصائيات"))
            print(f"خطأ في إحصائيات الردود: {e}")

    async def handle_export_responses(self, user: User, message: str):
        """معالج تصدير الردود"""
        try:
            from response_manager import response_manager

            # استخراج اسم الملف (اختياري)
            filename = None
            if len(message.split()) > 2:
                filename = message.replace("صدر الردود ", "").strip()
                if not filename.endswith('.json'):
                    filename += '.json'

            if response_manager.export_responses(filename):
                await self.highrise.chat(self.format_bot_message(f"✅ تم تصدير الردود بواسطة @{user.username}"))
                if filename:
                    await self.highrise.chat(self.format_bot_message(f"📁 اسم الملف: {filename}"))
                await self.highrise.chat(self.format_bot_message("💾 يمكنك العثور على الملف في مجلد المشروع"))
            else:
                await self.highrise.chat(self.format_bot_message("❌ فشل في تصدير الردود"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الردود المخصصة غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في تصدير الردود"))
            print(f"خطأ في تصدير الردود: {e}")

    async def handle_import_responses(self, user: User, message: str):
        """معالج استيراد الردود"""
        try:
            from response_manager import response_manager

            # استخراج اسم الملف
            filename = message.replace("استورد الردود ", "").strip()
            if not filename:
                await self.highrise.chat(self.format_bot_message("❌ يجب تحديد اسم الملف"))
                await self.highrise.chat('💡 استخدم: استورد الردود "اسم_الملف.json"')
                return

            # إزالة علامات التنصيص إذا وجدت
            filename = filename.strip('"')

            if not filename.endswith('.json'):
                filename += '.json'

            if response_manager.import_responses(filename):
                await self.highrise.chat(self.format_bot_message(f"✅ تم استيراد الردود بواسطة @{user.username}"))
                await self.highrise.chat(self.format_bot_message(f"📁 من الملف: {filename}"))
                await self.highrise.chat(self.format_bot_message("🔄 تم دمج الردود الجديدة مع الموجودة"))
            else:
                await self.highrise.chat(self.format_bot_message("❌ فشل في استيراد الردود"))
                await self.highrise.chat(self.format_bot_message("💡 تأكد من وجود الملف في مجلد المشروع"))

        except ImportError:
            await self.highrise.chat(self.format_bot_message("❌ نظام الردود المخصصة غير متاح"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في استيراد الردود"))
            print(f"خطأ في استيراد الردود: {e}")

    async def announce_level_up(self, username: str, level_result: dict):
        """الإعلان عن ترقية المستوى"""
        await asyncio.sleep(2)  # انتظار قليل بعد الرد
        await self.highrise.chat(self.format_bot_message(f"🎉 مبروك @{username}!"))
        await asyncio.sleep(0.5)
        await self.highrise.chat(self.format_bot_message(f"📈 ترقيت من المستوى {level_result['old_level']} إلى {level_result['new_level']}!"))
        await asyncio.sleep(0.5)
        await self.highrise.chat(self.format_bot_message(f"✨ {level_result['benefit']}"))

    async def handle_buy_vip(self, user: User, message: str):
        """معالج شراء VIP"""
        try:
            parts = message.split()
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ استخدم: شراء vip [مقدار_الغولد]"))
                await self.highrise.chat(self.format_bot_message(f"💰 تكلفة VIP: {vip_system.vip_cost} غولد لمدة {vip_system.vip_duration_days} يوم"))
                return

            gold_amount = int(parts[2])
            result = vip_system.purchase_vip(user.username, gold_amount)

            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"✅ @{user.username} {result['message']}"))
                await self.highrise.chat(self.format_bot_message("👑 مرحباً بك في نادي VIP!"))
                await self.highrise.chat(self.format_bot_message(f"📅 صالح حتى: {result['expiry_date']}"))

                # إرسال إيموت احتفالي
                try:
                    await self.highrise.send_emote("emote-celebrate", user.id)
                except:
                    pass
            else:
                await self.highrise.chat(result["message"])

        except ValueError:
            await self.highrise.chat(self.format_bot_message("❌ يجب إدخال رقم صحيح للغولد"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في شراء VIP"))
            print(f"خطأ في شراء VIP: {e}")

    async def handle_vip_info(self, user: User):
        """معالج معلومات VIP"""
        try:
            if vip_system.is_vip(user.username):
                vip_info = vip_system.get_vip_info(user.username)
                await self.highrise.chat(self.format_bot_message(f"👑 معلومات VIP لـ @{user.username}"))
                await self.highrise.chat(self.format_bot_message(f"📅 ينتهي في: {vip_info['expiry_date']}"))
                await self.highrise.chat(self.format_bot_message(f"⏳ الأيام المتبقية: {vip_info['days_left']} يوم"))
            else:
                await self.highrise.chat(self.format_bot_message(f"❌ @{user.username} لست عضو VIP"))
                await self.highrise.chat(self.format_bot_message(f"💰 يمكنك شراء العضوية بـ {vip_system.vip_cost} غولد"))
                await self.highrise.chat(self.format_bot_message("💡 استخدم: شراء vip [مقدار_الغولد]"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض معلومات VIP"))
            print(f"خطأ في معلومات VIP: {e}")

    async def handle_my_level(self, user: User):
        """معالج عرض مستوى المستخدم"""
        try:
            level_info = vip_system.get_user_level_info(user.username)

            await self.highrise.chat(self.format_bot_message(f"📊 مستوى @{user.username}"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🏆 المستوى: {level_info['level']}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"💬 التفاعلات: {level_info['interactions']}"))
            await asyncio.sleep(0.3)

            if not level_info['is_max_level']:
                await self.highrise.chat(self.format_bot_message(f"📈 التقدم: {level_info['progress']}%"))
                await asyncio.sleep(0.3)
                needed = level_info['next_level_requirement'] - level_info['interactions']
                await self.highrise.chat(self.format_bot_message(f"⬆️ تحتاج {needed} تفاعل للمستوى {level_info['next_level']}"))
            else:
                await self.highrise.chat(self.format_bot_message("👑 وصلت للمستوى الأقصى!"))

            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"✨ {level_info['benefit']}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض المستوى"))
            print(f"خطأ في عرض المستوى: {e}")

    async def handle_user_level(self, user: User, message: str):
        """معالج عرض مستوى مستخدم آخر"""
        try:
            target_username = message.split("@")[1].strip()
            level_info = vip_system.get_user_level_info(target_username)

            await self.highrise.chat(self.format_bot_message(f"📊 مستوى @{target_username}"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🏆 المستوى: {level_info['level']}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"💬 التفاعلات: {level_info['interactions']}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"✨ {level_info['benefit']}"))

        except IndexError:
            await self.highrise.chat(self.format_bot_message("❌ استخدم: مستوى @اسم_المستخدم"))
        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض مستوى المستخدم"))
            print(f"خطأ في عرض مستوى المستخدم: {e}")

    async def handle_leaderboard(self, user: User):
        """معالج عرض لوحة المتصدرين"""
        try:
            leaderboard = vip_system.get_leaderboard(10)

            if not leaderboard:
                await self.highrise.chat(self.format_bot_message("📊 لا توجد بيانات للمتصدرين بعد"))
                return

            await self.highrise.chat(self.format_bot_message("🏆 ═══ لوحة المتصدرين ═══"))
            await asyncio.sleep(0.5)

            for i, user_data in enumerate(leaderboard[:5], 1):
                medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
                username = user_data['username']
                level = user_data['level']
                interactions = user_data['interactions']

                await self.highrise.chat(self.format_bot_message(f"{medal} @{username} - مستوى {level} ({interactions} تفاعل)"))
                await asyncio.sleep(0.4)

            if len(leaderboard) > 5:
                await self.highrise.chat(self.format_bot_message(f"📈 وأكثر من {len(leaderboard)-5} مستخدم نشط!"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض المتصدرين"))
            print(f"خطأ في لوحة المتصدرين: {e}")



    async def handle_admin_add_vip(self, user: User, message: str):
        """معالج إضافة VIP بواسطة المشرف"""
        try:
            # تحليل الأمر: اضف vip @username [أيام]
            parts = message.split()
            if len(parts) < 3:
                await self.highrise.chat(self.format_bot_message("❌ استخدم: اضف vip @اسم_المستخدم [عدد_الأيام]"))
                await self.highrise.chat(self.format_bot_message("💡 مثال: اضف vip @john 30"))
                return

            target_username = parts[2].replace("@", "")
            days = 30  # افتراضي

            if len(parts) > 3:
                try:
                    days = int(parts[3])
                    if days <= 0:
                        await self.highrise.chat(self.format_bot_message("❌ عدد الأيام يجب أن يكون أكبر من صفر"))
                        return
                except ValueError:
                    await self.highrise.chat(self.format_bot_message("❌ عدد الأيام يجب أن يكون رقم صحيح"))
                    return

            result = vip_system.admin_add_vip(user.username, target_username, days)

            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"✅ {result['message']}"))
                await self.highrise.chat(self.format_bot_message(f"📅 صالح حتى: {result['expiry_date']}"))
                await self.highrise.chat(self.format_bot_message(f"⏰ المدة: {result['days']} يوم"))

                # إرسال إيموت احتفالي
                try:
                    room_users = await self.highrise.get_room_users()
                    target_user = next((u for u, _ in room_users.content
                                      if u.username.lower() == target_username.lower()), None)
                    if target_user:
                        await self.highrise.send_emote("emote-celebrate", target_user.id)
                except:
                    pass
            else:
                await self.highrise.chat(result["message"])

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في إضافة VIP"))
            print(f"خطأ في إضافة VIP بواسطة المشرف: {e}")

    async def handle_admin_set_level(self, user: User, message: str):
        """معالج تعديل مستوى المستخدم بواسطة المشرف"""
        try:
            # تحليل الأمر: مستوى @username رقم
            parts = message.split()
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ استخدم: مستوى @اسم_المستخدم رقم_المستوى"))
                await self.highrise.chat(self.format_bot_message("💡 مثال: مستوى @john 5"))
                await self.highrise.chat(self.format_bot_message("📊 المستويات المتاحة: 1-10"))
                return

            target_username = parts[1].replace("@", "")

            try:
                new_level = int(parts[2])
            except ValueError:
                await self.highrise.chat(self.format_bot_message("❌ المستوى يجب أن يكون رقم صحيح"))
                return

            result = vip_system.admin_set_level(user.username, target_username, new_level)

            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"✅ {result['message']}"))
                await self.highrise.chat(self.format_bot_message(f"✨ {result['benefit']}"))

                # إرسال إيموت احتفالي
                try:
                    room_users = await self.highrise.get_room_users()
                    target_user = next((u for u, _ in room_users.content
                                      if u.username.lower() == target_username.lower()), None)
                    if target_user:
                        await self.highrise.chat(self.format_bot_message(f"🎉 مبروك @{target_username} على المستوى الجديد!"))
                        await self.highrise.send_emote("emote-celebrate", target_user.id)
                except:
                    pass
            else:
                await self.highrise.chat(result["message"])

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في تعديل المستوى"))
            print(f"خطأ في تعديل المستوى بواسطة المشرف: {e}")

    async def handle_add_admin_command(self, user: User, message: str):
        """معالج أمر إضافة مشرف"""
        try:
            parts = message.split()
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: اضف مشرف @اسم_المستخدم"))
                return

            target_username = parts[2].replace("@", "")
            result = admin_system.add_admin(target_username, user.username)

            await self.highrise.chat(self.format_bot_message(result["message"]))
            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"👑 @{target_username} الآن مشرف في البوت!"))
                await self.highrise.chat(self.format_bot_message(f"📊 إجمالي المشرفين: {result['total_admins']}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في إضافة المشرف"))
            print(f"خطأ في إضافة مشرف: {e}")

    async def handle_remove_admin_command(self, user: User, message: str):
        """معالج أمر حذف مشرف"""
        try:
            parts = message.split()
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: حذف مشرف @اسم_المستخدم"))
                return

            target_username = parts[2].replace("@", "")
            result = admin_system.remove_admin(target_username, user.username)

            await self.highrise.chat(self.format_bot_message(result["message"]))
            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"📊 إجمالي المشرفين: {result['total_admins']}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في حذف المشرف"))
            print(f"خطأ في حذف مشرف: {e}")

    async def handle_show_admins_command(self, user: User):
        """معالج أمر عرض المشرفين"""
        try:
            stats = admin_system.get_admin_stats()

            await self.highrise.chat(self.format_bot_message("👑 ═══ مشرفي البوت ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🏛️ المشرف الأعلى: @{stats['super_admin']}"))
            await asyncio.sleep(0.3)

            if stats['admins_list']:
                await self.highrise.chat(self.format_bot_message("👥 المشرفين:"))
                for i, admin_name in enumerate(stats['admins_list'], 1):
                    await self.highrise.chat(self.format_bot_message(f"{i}. @{admin_name}"))
                    await asyncio.sleep(0.3)
            else:
                await self.highrise.chat(self.format_bot_message("📝 لا يوجد مشرفين إضافيين"))

            await self.highrise.chat(self.format_bot_message(f"📊 إجمالي المشرفين: {stats['total_admins']}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض المشرفين"))
            print(f"خطأ في عرض المشرفين: {e}")

    async def handle_settings_command(self, user: User):
        """معالج أمر الإعدادات"""
        try:
            if not settings_system:
                await self.highrise.chat(self.format_bot_message("❌ نظام الإعدادات غير متاح"))
                return

            await self.highrise.chat(self.format_bot_message("⚙️ ═══ إعدادات البوت ═══"))
            await asyncio.sleep(0.5)

            all_settings = settings_system.get_all_settings()

            await self.highrise.chat(self.format_bot_message("📋 الفئات المتاحة:"))
            await asyncio.sleep(0.3)

            for category in all_settings.keys():
                if category != "change_history":
                    await self.highrise.chat(self.format_bot_message(f"• {category}"))
                    await asyncio.sleep(0.2)

            await self.highrise.chat(self.format_bot_message("💡 استخدم: اعداد [فئة] [إعداد] [قيمة]"))
            await self.highrise.chat(self.format_bot_message("📝 مثال: اعداد commands attack.enabled true"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض الإعدادات"))
            print(f"خطأ في إعدادات: {e}")

    async def handle_setting_update_command(self, user: User, message: str):
        """معالج أمر تحديث إعداد"""
        try:
            # تحليل الأمر: اعداد [فئة] [إعداد] [قيمة]
            parts = message.split()
            if len(parts) < 4:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: اعداد [فئة] [إعداد] [قيمة]"))
                return

            category = parts[1]
            setting = parts[2]
            value = " ".join(parts[3:])

            # تحويل القيم
            if value.lower() == "true":
                value = True
            elif value.lower() == "false":
                value = False
            elif value.isdigit():
                value = int(value)
            elif "." in value and value.replace(".", "").isdigit():
                value = float(value)

            result = settings_system.update_setting(category, setting, value, user.username)
            await self.highrise.chat(self.format_bot_message(result["message"]))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في تحديث الإعداد"))
            print(f"خطأ في تحديث إعداد: {e}")

    async def handle_add_emote_command(self, user: User, message: str):
        """معالج أمر إضافة حركة"""
        try:
            # تحليل الأمر: اضف حركة [اسم] [قيمة] [وقت]
            parts = message.split()
            if len(parts) < 4:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message("📝 استخدم: اضف حركة [اسم] [قيمة] [وقت]"))
                await self.highrise.chat(self.format_bot_message("💡 مثال: اضف حركة رقصة dance-new 5.0"))
                return

            emote_name = parts[2]
            emote_value = parts[3]
            emote_time = float(parts[4]) if len(parts) > 4 else 3.0

            result = emote_manager.add_emote(emote_name, emote_value, emote_time, user.username)
            await self.highrise.chat(self.format_bot_message(result["message"]))

            if result["success"]:
                # تحديث قاموس الحركات في الذاكرة
                from emotes import emote_mapping
                emote_mapping[emote_name] = {
                    "value": emote_value,
                    "time": emote_time
                }

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في إضافة الحركة"))
            print(f"خطأ في إضافة حركة: {e}")

    async def handle_remove_emote_command(self, user: User, message: str):
        """معالج أمر حذف حركة"""
        try:
            parts = message.split()
            if len(parts) != 3:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ! استخدم: احذف حركة [اسم]"))
                return

            emote_name = parts[2]
            result = emote_manager.remove_emote(emote_name, user.username)
            await self.highrise.chat(self.format_bot_message(result["message"]))

            if result["success"]:
                # حذف من قاموس الحركات في الذاكرة
                from emotes import emote_mapping
                if emote_name in emote_mapping:
                    del emote_mapping[emote_name]

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في حذف الحركة"))
            print(f"خطأ في حذف حركة: {e}")

    async def handle_edit_emote_command(self, user: User, message: str):
        """معالج أمر تعديل حركة"""
        try:
            # تحليل الأمر: عدل حركة [اسم] [قيمة_جديدة] [وقت_جديد]
            parts = message.split()
            if len(parts) < 4:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message("📝 استخدم: عدل حركة [اسم] [قيمة_جديدة] [وقت_جديد]"))
                return

            emote_name = parts[2]
            new_value = parts[3] if len(parts) > 3 else None
            new_time = float(parts[4]) if len(parts) > 4 else None

            result = emote_manager.edit_emote(emote_name, new_value, new_time, user.username)
            await self.highrise.chat(self.format_bot_message(result["message"]))

            if result["success"]:
                # تحديث قاموس الحركات في الذاكرة
                from emotes import emote_mapping
                if emote_name in emote_mapping:
                    emote_mapping[emote_name]["value"] = new_value or emote_mapping[emote_name]["value"]
                    emote_mapping[emote_name]["time"] = new_time or emote_mapping[emote_name]["time"]

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في تعديل الحركة"))
            print(f"خطأ في تعديل حركة: {e}")

    async def handle_show_custom_emotes_command(self, user: User):
        """معالج أمر عرض الحركات المخصصة"""
        try:
            custom_emotes = emote_manager.get_all_emotes()

            if not custom_emotes:
                await self.highrise.chat(self.format_bot_message("📝 لا توجد حركات مخصصة بعد"))
                return

            await self.highrise.chat(self.format_bot_message("🎭 ═══ الحركات المخصصة ═══"))
            await asyncio.sleep(0.5)

            for i, (name, data) in enumerate(custom_emotes.items(), 1):
                emote_info = f"{i}. {name} - {data['value']} ({data['time']}s)"
                await self.highrise.chat(self.format_bot_message(emote_info))
                await asyncio.sleep(0.3)

            await self.highrise.chat(self.format_bot_message(f"📊 إجمالي: {len(custom_emotes)} حركة مخصصة"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض الحركات المخصصة"))
            print(f"خطأ في عرض الحركات المخصصة: {e}")

    async def handle_add_room_command(self, user: User, message: str):
        """معالج أمر إضافة غرفة جديدة"""
        try:
            # تحليل الأمر: اضف روم "اسم_الروم" "معرف_الروم" "رابط_الروم"
            parts = message.split('"')
            if len(parts) < 6:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: اضف روم "اسم_الروم" "معرف_الروم" "رابط_الروم"'))
                await self.highrise.chat(self.format_bot_message('💡 مثال: اضف روم "القاعة الرئيسية" "64862e0f2c8cb9ca3a3bf247" "https://highrise.game/..."'))
                return

            room_name = parts[1].strip()
            room_id = parts[3].strip()
            room_link = parts[5].strip()

            if not room_name or not room_id or not room_link:
                await self.highrise.chat(self.format_bot_message("❌ جميع الحقول مطلوبة"))
                return

            result = room_system.add_room(room_name, room_id, room_link, user.username)

            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"✅ {result['message']}"))
                await self.highrise.chat(self.format_bot_message(f"🏠 الاسم: {room_name}"))
                await self.highrise.chat(self.format_bot_message(f"🆔 المعرف: {room_id}"))
                await self.highrise.chat(self.format_bot_message(f"🔗 الرابط: {room_link}"))
                await self.highrise.chat(self.format_bot_message(f"📊 إجمالي الغرف: {result['total_rooms']}"))
            else:
                await self.highrise.chat(self.format_bot_message(result["message"]))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في إضافة الغرفة"))
            print(f"خطأ في إضافة غرفة: {e}")

    async def handle_remove_room_command(self, user: User, message: str):
        """معالج أمر حذف غرفة"""
        try:
            # تحليل الأمر: احذف روم "اسم_الروم"
            parts = message.split('"')
            if len(parts) < 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: احذف روم "اسم_الروم"'))
                return

            room_name = parts[1].strip()

            if not room_name:
                await self.highrise.chat(self.format_bot_message("❌ يجب تحديد اسم الغرفة"))
                return

            result = room_system.remove_room(room_name, user.username)

            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"✅ {result['message']}"))
                await self.highrise.chat(self.format_bot_message(f"📊 إجمالي الغرف المتبقية: {result['total_rooms']}"))
            else:
                await self.highrise.chat(self.format_bot_message(result["message"]))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في حذف الغرفة"))
            print(f"خطأ في حذف غرفة: {e}")

    async def handle_show_room_command(self, user: User, message: str):
        """معالج أمر عرض معلومات الغرفة مع الرابط"""
        try:
            # تحليل الأمر: اعرض روم "اسم_الروم"
            parts = message.split('"')
            if len(parts) < 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: اعرض روم "اسم_الروم"'))
                return

            room_name = parts[1].strip()
            room_info = room_system.get_room_info(room_name)

            if not room_info:
                await self.highrise.chat(self.format_bot_message(f"❌ الغرفة '{room_name}' غير موجودة"))
                
                # اقتراح غرف مشابهة
                similar_rooms = room_system.search_rooms(room_name)
                if similar_rooms:
                    await self.highrise.chat(self.format_bot_message("💡 هل تقصد إحدى هذه الغرف؟"))
                    for room in similar_rooms[:3]:
                        await self.highrise.chat(self.format_bot_message(f"• {room}"))
                return

            # عرض معلومات الغرفة
            await self.highrise.chat(self.format_bot_message(f"🏠 ═══ غرفة {room_name} ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"📊 عدد النقلات: {room_info.get('transfer_count', 0)}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👤 أضافها: @{room_info['added_by']}"))
            await asyncio.sleep(0.3)
            
            # عرض الرابط بدون تنسيق الألوان
            await self.highrise.chat(f"🔗 الرابط: {room_info['room_link']}")
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message("💡 انقر على الرابط للانتقال إلى الغرفة"))

            # تسجيل عرض الغرفة
            room_system.log_transfer(user.username, room_name, user.username, "view")

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض معلومات الغرفة"))
            print(f"خطأ في عرض الغرفة: {e}")

    async def handle_transfer_self_command(self, user: User, message: str):
        """معالج أمر نقل النفس إلى غرفة"""
        try:
            # تحليل الأمر: انقلني لروم "اسم_الروم"
            parts = message.split('"')
            if len(parts) < 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: انقلني لروم "اسم_الروم"'))
                return

            room_name = parts[1].strip()
            room_info = room_system.get_room_info(room_name)

            if not room_info:
                await self.highrise.chat(self.format_bot_message(f"❌ الغرفة '{room_name}' غير موجودة"))
                
                # اقتراح غرف مشابهة
                similar_rooms = room_system.search_rooms(room_name)
                if similar_rooms:
                    await self.highrise.chat(self.format_bot_message("💡 هل تقصد إحدى هذه الغرف؟"))
                    for room in similar_rooms[:3]:
                        await self.highrise.chat(self.format_bot_message(f"• {room}"))
                return

            # تنفيذ النقل
            success = await self.transfer_user_to_room(user, room_info, user.username, "self")

            if success:
                # تسجيل العملية
                room_system.log_transfer(user.username, room_name, user.username, "self")
                
                await self.highrise.chat(self.format_bot_message(f"🚀 @{user.username} يتم نقلك إلى غرفة '{room_name}'"))
                await self.highrise.chat(self.format_bot_message("🔄 جاري فتح الغرفة..."))
                await asyncio.sleep(1)
                await self.highrise.chat(self.format_bot_message("👋 استمتع في الغرفة الجديدة!"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عملية النقل"))
            print(f"خطأ في نقل المستخدم لنفسه: {e}")

    async def handle_transfer_user_command(self, user: User, message: str):
        """معالج أمر نقل مستخدم آخر إلى غرفة"""
        try:
            # تحليل الأمر: انقل @المستخدم لروم "اسم_الروم"
            if not message.startswith("انقل @"):
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: انقل @المستخدم لروم "اسم_الروم"'))
                return

            # استخراج اسم المستخدم
            at_split = message.split("@")[1]
            space_split = at_split.split(" لروم ")
            
            if len(space_split) != 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ في تحديد المستخدم والغرفة"))
                return

            target_username = space_split[0].strip()
            room_part = space_split[1].strip()

            # استخراج اسم الغرفة
            if not room_part.startswith('"') or not room_part.endswith('"'):
                await self.highrise.chat(self.format_bot_message("❌ يجب وضع اسم الغرفة بين علامتي تنصيص"))
                return

            room_name = room_part[1:-1].strip()

            # التحقق من وجود المستخدم في الغرفة
            room_users = await self.highrise.get_room_users()
            target_user = next((u for u, _ in room_users.content 
                              if u.username.lower() == target_username.lower()), None)

            if not target_user:
                await self.highrise.chat(self.format_bot_message(f"❌ المستخدم @{target_username} غير موجود في الغرفة"))
                return

            # التحقق من وجود الغرفة
            room_info = room_system.get_room_info(room_name)
            if not room_info:
                await self.highrise.chat(self.format_bot_message(f"❌ الغرفة '{room_name}' غير موجودة"))
                return

            # تنفيذ النقل
            success = await self.transfer_user_to_room(target_user, room_info, user.username, "admin")

            if success:
                # تسجيل العملية
                room_system.log_transfer(target_username, room_name, user.username, "admin")
                
                await self.highrise.chat(self.format_bot_message(f"🚀 تم نقل @{target_username} إلى غرفة '{room_name}' بواسطة @{user.username}"))
                await self.highrise.chat(self.format_bot_message("✅ تمت العملية بنجاح!"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عملية النقل"))
            print(f"خطأ في نقل المستخدم: {e}")

    async def transfer_user_to_room(self, target_user: User, room_info: dict, requester: str, transfer_type: str) -> bool:
        """تنفيذ عملية النقل الفعلية مع إجبار المستخدم على الانتقال"""
        try:
            room_id = room_info["room_id"]
            room_link = room_info["room_link"]
            room_name = next((name for name, data in room_system.get_all_rooms().items() 
                             if data.get("room_id") == room_id), "الغرفة الجديدة")

            # إنشاء رابط النقل
            if "highrise.game" in room_link:
                transfer_link = room_link
            else:
                transfer_link = f"https://highrise.game/room/{room_id}"

            # نظام النقل القسري المحسن
            await self.execute_forced_transfer(target_user, transfer_link, room_name, requester)
            
            return True

        except Exception as e:
            print(f"خطأ في عملية النقل: {e}")
            return False

    async def execute_forced_transfer(self, target_user: User, transfer_link: str, room_name: str, requester: str):
        """تنفيذ النقل القسري مع ضغط نفسي"""
        try:
            # المرحلة 1: إعلان النقل وتجميد المستخدم
            await self.highrise.chat(self.format_bot_message(f"🚨 عملية نقل عاجلة لـ @{target_user.username}!"))
            await asyncio.sleep(1)
            
            # تجميد المستخدم لمنعه من الحركة
            room_users = await self.highrise.get_room_users()
            target_position = None
            for u_obj, pos in room_users.content:
                if u_obj.id == target_user.id:
                    target_position = pos
                    break
            
            if target_position:
                freeze_task = asyncio.create_task(self.freeze_user_position(target_user, target_position))
                if target_user.id not in self.position_tasks:
                    self.position_tasks[target_user.id] = []
                self.position_tasks[target_user.id].append(freeze_task)

            # المرحلة 2: رسائل الضغط المتتالية
            pressure_messages = [
                f"⚡ @{target_user.username} يتم تحضير النقل إلى {room_name}...",
                f"🔄 @{target_user.username} العملية إجبارية ولا يمكن إلغاؤها!",
                f"⏰ @{target_user.username} لديك 10 ثوانِ للنقر على الرابط!",
                f"🎯 الرابط: {transfer_link}",
                f"🚀 @{target_user.username} انقر الآن أو ستفقد إمكانية العودة!"
            ]

            for message in pressure_messages:
                await self.highrise.chat(self.format_bot_message(message))
                await asyncio.sleep(2)

            # المرحلة 3: إجراءات التحفيز القسري
            await self.highrise.chat(self.format_bot_message(f"⚠️ @{target_user.username} بدء العد التنازلي..."))
            
            # العد التنازلي مع حركات مقلقة
            for i in range(5, 0, -1):
                await self.highrise.chat(self.format_bot_message(f"⏱️ {i}..."))
                # إرسال حركة مقلقة
                try:
                    disturbing_emotes = ["emote-teleporting", "emote-float", "emote-gravity", "dance-weird"]
                    selected_emote = random.choice(disturbing_emotes)
                    await self.highrise.send_emote(selected_emote, target_user.id)
                except:
                    pass
                await asyncio.sleep(1)

            # المرحلة 4: التهديد النهائي والإجبار
            await self.highrise.chat(self.format_bot_message(f"💥 @{target_user.username} انتهى الوقت!"))
            await asyncio.sleep(1)
            
            # رسائل إجبار قوية
            force_messages = [
                f"🌪️ @{target_user.username} سيتم طردك من الغرفة إذا لم تنتقل!",
                f"☠️ آخر فرصة: {transfer_link}",
                f"🔥 @{target_user.username} العملية نهائية - انقر الآن!"
            ]

            for message in force_messages:
                await self.highrise.chat(self.format_bot_message(message))
                # إضافة حركة ضغط
                try:
                    await self.highrise.send_emote("emote-pose7", target_user.id)
                except:
                    pass
                await asyncio.sleep(1.5)

            # المرحلة 5: الضغط النفسي المكثف
            await self.start_psychological_pressure(target_user, transfer_link, room_name)

        except Exception as e:
            print(f"خطأ في تنفيذ النقل القسري: {e}")

    async def start_psychological_pressure(self, target_user: User, transfer_link: str, room_name: str):
        """بدء الضغط النفسي المكثف"""
        try:
            # تتبع لا نهائي للمستخدم
            if self.following_task:
                self.following_task.cancel()
            
            self.following_username = target_user.username
            self.following_task = asyncio.create_task(self.follow_user(target_user))
            
            await self.highrise.chat(self.format_bot_message(f"👁️ @{target_user.username} سأتتبعك حتى تنتقل للغرفة!"))
            await asyncio.sleep(2)

            # رسائل ضغط مستمرة كل 5 ثوان
            pressure_count = 0
            max_pressure = 20  # 20 رسالة ضغط = دقيقة ونصف
            
            while pressure_count < max_pressure:
                pressure_texts = [
                    f"🔗 @{target_user.username} الرابط: {transfer_link}",
                    f"⚡ @{target_user.username} لن أتوقف حتى تنتقل!",
                    f"🎯 @{target_user.username} الغرفة: {room_name}",
                    f"🚀 @{target_user.username} انقر وانتقل فوراً!",
                    f"💫 @{target_user.username} لا مفر من النقل!",
                    f"🌟 @{target_user.username} {transfer_link}"
                ]
                
                selected_text = random.choice(pressure_texts)
                await self.highrise.chat(self.format_bot_message(selected_text))
                
                # حركة ضغط مع كل رسالة
                try:
                    pressure_emotes = ["emote-teleporting", "dance-tiktok10", "emote-magic", "emote-float"]
                    await self.highrise.send_emote(random.choice(pressure_emotes), target_user.id)
                except:
                    pass
                
                pressure_count += 1
                await asyncio.sleep(5)  # كل 5 ثوان

            # رسالة نهائية
            await self.highrise.chat(self.format_bot_message(f"😤 @{target_user.username} سأستمر في التتبع حتى تنتقل!"))
            await self.highrise.chat(self.format_bot_message(f"🔗 الرابط الأخير: {transfer_link}"))

        except Exception as e:
            print(f"خطأ في الضغط النفسي: {e}")

    async def handle_show_rooms_command(self, user: User):
        """معالج أمر عرض قائمة الغرف"""
        try:
            all_rooms = room_system.get_all_rooms()

            if not all_rooms:
                await self.highrise.chat(self.format_bot_message("📝 لا توجد غرف مضافة بعد"))
                await self.highrise.chat(self.format_bot_message('💡 استخدم: اضف روم "اسم" "معرف" "رابط" لإضافة غرفة'))
                return

            await self.highrise.chat(self.format_bot_message("🏠 ═══ قائمة الغرف المتاحة ═══"))
            await asyncio.sleep(0.5)

            for i, (room_name, room_data) in enumerate(all_rooms.items(), 1):
                transfer_count = room_data.get("transfer_count", 0)
                await self.highrise.chat(self.format_bot_message(f"{i}. {room_name}"))
                await self.highrise.chat(self.format_bot_message(f"   📊 عدد النقلات: {transfer_count}"))
                await asyncio.sleep(0.5)

            await self.highrise.chat(self.format_bot_message(f"📊 إجمالي الغرف: {len(all_rooms)}"))
            await self.highrise.chat(self.format_bot_message('💡 استخدم: انقلني لروم "اسم_الغرفة" للانتقال'))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض قائمة الغرف"))
            print(f"خطأ في عرض الغرف: {e}")

    async def handle_room_info_command(self, user: User, message: str):
        """معالج أمر عرض معلومات غرفة"""
        try:
            # تحليل الأمر: معلومات روم "اسم_الروم"
            parts = message.split('"')
            if len(parts) < 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: معلومات روم "اسم_الروم"'))
                return

            room_name = parts[1].strip()
            room_info = room_system.get_room_info(room_name)

            if not room_info:
                await self.highrise.chat(self.format_bot_message(f"❌ الغرفة '{room_name}' غير موجودة"))
                return

            await self.highrise.chat(self.format_bot_message(f"🏠 ═══ معلومات غرفة {room_name} ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🆔 المعرف: {room_info['room_id']}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🔗 الرابط: {room_info['room_link']}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"👤 أضافها: @{room_info['added_by']}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"📅 تاريخ الإضافة: {room_info['added_at'][:10]}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"📊 عدد النقلات: {room_info.get('transfer_count', 0)}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"📝 الوصف: {room_info.get('description', 'لا يوجد وصف')}"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض معلومات الغرفة"))
            print(f"خطأ في معلومات الغرفة: {e}")

    async def handle_room_stats_command(self, user: User):
        """معالج أمر إحصائيات الغرف"""
        try:
            stats = room_system.get_room_stats()

            await self.highrise.chat(self.format_bot_message("📊 ═══ إحصائيات نظام الغرف ═══"))
            await asyncio.sleep(0.5)
            await self.highrise.chat(self.format_bot_message(f"🏠 إجمالي الغرف: {stats['total_rooms']}"))
            await asyncio.sleep(0.3)
            await self.highrise.chat(self.format_bot_message(f"🚀 إجمالي النقلات: {stats['total_transfers']}"))
            await asyncio.sleep(0.3)

            if stats['most_used_room']:
                await self.highrise.chat(self.format_bot_message(f"⭐ أكثر الغرف استخداماً: {stats['most_used_room']}"))
                await self.highrise.chat(self.format_bot_message(f"📈 عدد الاستخدامات: {stats['most_used_count']}"))
            else:
                await self.highrise.chat(self.format_bot_message("📝 لا توجد غرف مستخدمة بعد"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في عرض الإحصائيات"))
            print(f"خطأ في إحصائيات الغرف: {e}")

    async def handle_search_rooms_command(self, user: User, message: str):
        """معالج أمر البحث في الغرف"""
        try:
            # تحليل الأمر: ابحث غرف "النص"
            parts = message.split('"')
            if len(parts) < 2:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: ابحث غرف "النص_المراد_البحث_عنه"'))
                return

            search_query = parts[1].strip()
            
            if not search_query:
                await self.highrise.chat(self.format_bot_message("❌ يجب كتابة نص للبحث"))
                return

            matching_rooms = room_system.search_rooms(search_query)

            if not matching_rooms:
                await self.highrise.chat(self.format_bot_message(f"❌ لم يتم العثور على غرف تحتوي على '{search_query}'"))
                return

            await self.highrise.chat(self.format_bot_message(f"🔍 ═══ نتائج البحث عن '{search_query}' ═══"))
            await asyncio.sleep(0.5)

            for i, room_name in enumerate(matching_rooms, 1):
                room_info = room_system.get_room_info(room_name)
                transfers = room_info.get('transfer_count', 0) if room_info else 0
                await self.highrise.chat(self.format_bot_message(f"{i}. {room_name} ({transfers} نقلة)"))
                await asyncio.sleep(0.3)

            await self.highrise.chat(self.format_bot_message(f"📊 تم العثور على {len(matching_rooms)} غرفة"))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في البحث"))
            print(f"خطأ في البحث عن الغرف: {e}")

    async def handle_edit_room_command(self, user: User, message: str):
        """معالج أمر تعديل غرفة"""
        try:
            # تحليل الأمر: عدل روم "الاسم_القديم" "الاسم_الجديد" "الرابط_الجديد"
            parts = message.split('"')
            if len(parts) < 6:
                await self.highrise.chat(self.format_bot_message("❌ تنسيق خاطئ!"))
                await self.highrise.chat(self.format_bot_message('📝 استخدم: عدل روم "الاسم_القديم" "الاسم_الجديد" "الرابط_الجديد"'))
                await self.highrise.chat(self.format_bot_message('💡 لعدم تغيير حقل معين، اتركه فارغاً ""'))
                return

            old_name = parts[1].strip()
            new_name = parts[3].strip() if parts[3].strip() else None
            new_link = parts[5].strip() if parts[5].strip() else None

            if not old_name:
                await self.highrise.chat(self.format_bot_message("❌ يجب تحديد اسم الغرفة الحالي"))
                return

            result = room_system.edit_room(old_name, new_name, new_link, None, user.username)

            if result["success"]:
                await self.highrise.chat(self.format_bot_message(f"✅ {result['message']}"))
                if result["changes"]:
                    changes_text = "، ".join(result["changes"])
                    await self.highrise.chat(self.format_bot_message(f"📝 تم تعديل: {changes_text}"))
            else:
                await self.highrise.chat(self.format_bot_message(result["message"]))

        except Exception as e:
            await self.highrise.chat(self.format_bot_message("❌ خطأ في تعديل الغرفة"))
            print(f"خطأ في تعديل الغرفة: {e}")

    async def on_tip(self, sender: User, receiver: User, tip: CurrencyItem | Item) -> None:
        """معالج الإكراميات مع تسجيل النظام"""
        try:
            # استخراج معلومات التيب بأمان وتحويلها لنصوص
            tip_amount = getattr(tip, 'amount', 1)
            tip_type = getattr(tip, 'type', 'unknown')

            # تحويل نوع التيب إلى نص آمن للـ JSON
            if hasattr(tip_type, 'value'):
                tip_type_str = str(tip_type.value)
            elif hasattr(tip_type, 'name'):
                tip_type_str = str(tip_type.name)
            else:
                tip_type_str = str(tip_type)

            # تسجيل الإكرامية في النظام
            if gold_tip_system:
                gold_tip_system.log_individual_tip(
                    sender.username,
                    receiver.username,
                    tip_amount,
                    tip_type_str  # استخدام النص المحول
                )

            message = f"🎁 {sender.username} أرسل {tip_amount} غولد لـ {receiver.username}. شكراً جزيلاً! 💎"
            await self.highrise.chat(message)

            # إضافة تفاعل للمرسل والمستقبل
            if vip_system:
                # تفاعل للمرسل
                sender_result = vip_system.add_interaction(sender.username)
                if sender_result.get("level_up"):
                    await asyncio.sleep(1)
                    await self.announce_level_up(sender.username, sender_result)

                # تفاعل للمستقبل
                receiver_result = vip_system.add_interaction(receiver.username)
                if receiver_result.get("level_up"):
                    await asyncio.sleep(2)
                    await self.announce_level_up(receiver.username, receiver_result)

            # تحديث محفظة البوت إذا كان المستقبل هو البوت
            if hasattr(self.highrise, 'my_id') and receiver.id == getattr(self.highrise, 'my_id', None):
                wallet = self.load_bot_wallet()
                wallet['gold'] = wallet.get('gold', 0) + tip_amount
                self.save_bot_wallet()

        except Exception as e:
            print(f"خطأ في معالج الإكراميات: {e}")
            # رسالة احتياطية
            try:
                amount = getattr(tip, 'amount', 'مجهول')
                message = f"🎁 {sender.username} أرسل {amount} لـ {receiver.username}. شكراً جزيلاً!"
                await self.highrise.chat(message)
            except:
                message = f"🎁 {sender.username} أرسل إكرامية لـ {receiver.username}.شكراً جزيلاً!"
                await self.highrise.chat(message)

    async def run(self, room_id, token) -> None:
        await __main__.main(self, room_id, token)


class WebServer():

    def __init__(self):
        self.app = Flask(__name__)

        @self.app.route('/')
        def index() -> str:
            return "🤖 البوت يعمل بكفاءة عالية! ✅"

    def run(self) -> None:
        self.app.run(host='0.0.0.0', port=5000)

    def keep_alive(self):
        t = Thread(target=self.run)
        t.start()

class RunBot():
    room_id = "6878b8c07a7c128ae5b1a961"
    bot_token = "4360b4d26a43709d69021209cd2b507f6490836f41b2feaf73bab7c431e8c4ea"
    bot_file = "main"
    bot_class = "Bot"

    def __init__(self) -> None:
        self.definitions = [
            BotDefinition(
                getattr(import_module(self.bot_file), self.bot_class)(),
                self.room_id, self.bot_token)
        ]

    def run_loop(self) -> None:
        """حلقة تشغيل محسنة مع معالجة أفضل لإعادة الاتصال"""
        reconnect_attempts = 0
        max_reconnect_attempts = 15

        print(f"🔧 التحقق من الإعدادات:")
        print(f"   معرف الغرفة: {self.room_id}")
        print(f"   طول الرمز المميز: {len(self.bot_token)} حرف")

        while reconnect_attempts < max_reconnect_attempts:
            try:
                print(f"🚀 بدء البوت... المحاولة {reconnect_attempts + 1}")
                arun(main(self.definitions))

            except KeyboardInterrupt:
                print("⏹️ تم إيقاف البوت بواسطة المستخدم")
                break

            except Exception as e:
                import traceback
                error_str = str(e).lower()

                # معالجة خاصة لخطأ "Room not found"
                if "room not found" in error_str:
                    print("❌ خطأ: الغرفة غير موجودة!")
                    print("🔧 تأكد من:")
                    print("   1. صحة معرف الغرفة")
                    print("   2. أن الغرفة موجودة ونشطة")
                    print("   3. أن البوت له صلاحية الدخول للغرفة")
                    break  # توقف عن المحاولة في حالة هذا الخطأ

                # التعامل مع أخطاء الاتصال المختلفة
                elif any(keyword in error_str for keyword in ["transport", "connection", "closing", "multilogin", "websocket"]):
                    reconnect_attempts += 1
                    wait_time = min(90, 15 * reconnect_attempts)
                    print(f"🔄 خطأ اتصال، إعادة المحاولة خلال {wait_time} ثانية... ({reconnect_attempts}/{max_reconnect_attempts})")
                    time.sleep(wait_time)
                    continue
                else:
                    print("❌ حدث خطأ:")
                    traceback.print_exc()
                    reconnect_attempts += 1
                    wait_time = min(60, 10 * reconnect_attempts)
                    print(f"🔄 إعادة الاتصال خلال {wait_time} ثانية... (المحاولة {reconnect_attempts}/{max_reconnect_attempts})")
                    time.sleep(wait_time)
                    continue

        print("⛔ تم الوصول للحد الأقصى من محاولات إعادة الاتصال")
        print("🔧 يرجى التحقق من الاتصال بالإنترنت ومعلومات البوت")


if __name__ == "__main__":
    print("🎯 بدء تشغيل البوت المحسن...")
    WebServer().keep_alive()
    RunBot().run_loop()