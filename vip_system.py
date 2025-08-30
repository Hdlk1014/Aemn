"""
نظام VIP والمراحل للبوتة ليان
يتضمن شراء عضوية VIP بـ 100 غولد ونظام المراحل
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional

# استيراد العناصر الضرورية لـ Highrise
from highrise import User, CurrencyItem, Item

# افتراض أن VIPSystem تم تحميلها بشكل صحيح
class VIPSystem:
    def __init__(self):
        self.vip_file = "vip_data.json"
        self.levels_file = "user_levels.json"
        self.vip_data = self.load_vip_data()
        self.user_levels = self.load_user_levels()

        # إعدادات النظام
        self.vip_cost = 100  # تكلفة العضوية المميزة
        self.vip_duration_days = 30  # مدة العضوية بالأيام

        # المستخدمون ذوو العضوية الدائمة
        self.permanent_vips = ["cut_e"]

        # إضافة cut_e تلقائياً كعضو VIP دائم
        self.ensure_permanent_vips()

        # نظام المراحل
        self.level_requirements = {
            1: 0,      # المستوى الأول
            2: 10,     # 10 تفاعلات
            3: 25,     # 25 تفاعل
            4: 50,     # 50 تفاعل
            5: 100,    # 100 تفاعل
            6: 200,    # 200 تفاعل
            7: 400,    # 400 تفاعل
            8: 700,    # 700 تفاعل
            9: 1200,   # 1200 تفاعل
            10: 2000   # 2000 تفاعل (المستوى الأقصى)
        }

        # مكافآت المراحل
        self.level_benefits = {
            1: "مرحبا بك في البداية! 🌟",
            2: "أصبحت أكثر نشاطاً! 💫",
            3: "مستخدم متفاعل رائع! ⭐",
            4: "عضو نشط في المجتمع! 🔥",
            5: "محادث ماهر! 💎",
            6: "شخصية مميزة! 👑",
            7: "أسطورة التفاعل! 🏆",
            8: "خبير المحادثات! 🌟",
            9: "نجم المجتمع! ⚡",
            10: "إمبراطور التفاعل! 👑💎"
        }

        # تحميل محفظة البوت
        self.bot_wallet = self.load_bot_wallet()


    def load_vip_data(self) -> Dict:
        """تحميل بيانات VIP"""
        try:
            if os.path.exists(self.vip_file):
                with open(self.vip_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل بيانات VIP: {e}")

        return {
            "vip_members": {},  # {username: {expiry_date: str, purchase_date: str}}
            "pending_purchases": {},  # {username: {amount: int, timestamp: str}}
            "purchase_history": []  # سجل المشتريات
        }

    def load_user_levels(self) -> Dict:
        """تحميل بيانات مراحل المستخدمين"""
        try:
            if os.path.exists(self.levels_file):
                with open(self.levels_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل بيانات المراحل: {e}")

        return {
            "user_stats": {},  # {username: {level: int, interactions: int, last_update: str}}
            "level_history": []  # سجل ترقيات المراحل
        }

    def load_bot_wallet(self) -> Dict:
        """تحميل محفظة البوت"""
        wallet_file = "bot_wallet.json"
        try:
            if os.path.exists(wallet_file):
                with open(wallet_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل محفظة البوت: {e}")

        return {"gold": 0}


    def save_vip_data(self):
        """حفظ بيانات VIP"""
        try:
            with open(self.vip_file, 'w', encoding='utf-8') as f:
                json.dump(self.vip_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ بيانات VIP: {e}")

    def save_user_levels(self):
        """حفظ بيانات المراحل"""
        try:
            with open(self.levels_file, 'w', encoding='utf-8') as f:
                json.dump(self.user_levels, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ بيانات المراحل: {e}")

    def save_bot_wallet(self):
        """حفظ محفظة البوت"""
        wallet_file = "bot_wallet.json"
        try:
            with open(wallet_file, 'w', encoding='utf-8') as f:
                json.dump(self.bot_wallet, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ محفظة البوت: {e}")


    def ensure_permanent_vips(self):
        """ضمان وجود المستخدمين ذوي العضوية الدائمة"""
        for username in self.permanent_vips:
            if username not in self.vip_data["vip_members"]:
                # إضافة عضوية دائمة (تنتهي بعد 100 سنة)
                permanent_expiry = datetime.now() + timedelta(days=36500)  # 100 سنة

                self.vip_data["vip_members"][username] = {
                    "expiry_date": permanent_expiry.isoformat(),
                    "purchase_date": datetime.now().isoformat(),
                    "gold_paid": 0,
                    "permanent": True
                }
                self.save_vip_data()
                print(f"✅ تم إضافة عضوية دائمة لـ {username}")

    def purchase_vip(self, username: str, gold_amount: int) -> Dict:
        """شراء عضوية VIP"""
        if gold_amount < self.vip_cost:
            return {
                "success": False,
                "message": f"❌ تحتاج {self.vip_cost} غولد لشراء VIP (لديك {gold_amount})"
            }

        # حساب تاريخ انتهاء العضوية
        now = datetime.now()
        expiry_date = now + timedelta(days=self.vip_duration_days)

        # إضافة/تجديد العضوية
        self.vip_data["vip_members"][username] = {
            "expiry_date": expiry_date.isoformat(),
            "purchase_date": now.isoformat(),
            "gold_paid": gold_amount
        }

        # إضافة لسجل المشتريات
        self.vip_data["purchase_history"].append({
            "username": username,
            "gold_amount": gold_amount,
            "purchase_date": now.isoformat(),
            "expiry_date": expiry_date.isoformat()
        })

        self.save_vip_data()

        return {
            "success": True,
            "message": f"🎉 تم شراء VIP بنجاح! صالح لـ {self.vip_duration_days} يوم",
            "expiry_date": expiry_date.strftime("%Y-%m-%d")
        }

    def is_vip(self, username: str) -> bool:
        """فحص إذا كان المستخدم VIP ساري"""
        # فحص العضوية الدائمة أولاً
        if username in self.permanent_vips:
            return True

        if username not in self.vip_data["vip_members"]:
            return False

        vip_info = self.vip_data["vip_members"][username]

        # فحص إذا كانت عضوية دائمة
        if vip_info.get("permanent", False):
            return True

        expiry_str = vip_info["expiry_date"]
        expiry_date = datetime.fromisoformat(expiry_str)

        if datetime.now() > expiry_date:
            # انتهت العضوية
            del self.vip_data["vip_members"][username]
            self.save_vip_data()
            return False

        return True

    def get_vip_info(self, username: str) -> Optional[Dict]:
        """الحصول على معلومات VIP للمستخدم"""
        if not self.is_vip(username):
            return None

        vip_data = self.vip_data["vip_members"][username]
        expiry_date = datetime.fromisoformat(vip_data["expiry_date"])
        days_left = (expiry_date - datetime.now()).days

        return {
            "expiry_date": expiry_date.strftime("%Y-%m-%d"),
            "days_left": days_left,
            "purchase_date": vip_data["purchase_date"]
        }

    def add_interaction(self, username: str) -> Dict:
        """إضافة تفاعل للمستخدم وفحص الترقية"""
        if username not in self.user_levels["user_stats"]:
            self.user_levels["user_stats"][username] = {
                "level": 1,
                "interactions": 0,
                "last_update": datetime.now().isoformat()
            }

        # زيادة التفاعلات
        self.user_levels["user_stats"][username]["interactions"] += 1
        self.user_levels["user_stats"][username]["last_update"] = datetime.now().isoformat()

        # فحص الترقية
        current_level = self.user_levels["user_stats"][username]["level"]
        interactions = self.user_levels["user_stats"][username]["interactions"]

        new_level = self.calculate_level(interactions)

        result = {"level_up": False}

        if new_level > current_level:
            # ترقية!
            self.user_levels["user_stats"][username]["level"] = new_level

            # إضافة لسجل الترقيات
            self.user_levels["level_history"].append({
                "username": username,
                "old_level": current_level,
                "new_level": new_level,
                "interactions": interactions,
                "timestamp": datetime.now().isoformat()
            })

            result = {
                "level_up": True,
                "old_level": current_level,
                "new_level": new_level,
                "benefit": self.level_benefits.get(new_level, "مستوى جديد!")
            }

        self.save_user_levels()
        return result

    def calculate_level(self, interactions: int) -> int:
        """حساب المستوى بناءً على التفاعلات"""
        level = 1
        for req_level, req_interactions in self.level_requirements.items():
            if interactions >= req_interactions:
                level = req_level
            else:
                break
        return level

    def get_user_level_info(self, username: str) -> Dict:
        """الحصول على معلومات مستوى المستخدم"""
        if username not in self.user_levels["user_stats"]:
            return {
                "level": 1,
                "interactions": 0,
                "next_level_requirement": self.level_requirements[2],
                "progress": 0
            }

        stats = self.user_levels["user_stats"][username]
        current_level = stats["level"]
        interactions = stats["interactions"]

        # حساب متطلبات المستوى التالي
        next_level = current_level + 1 if current_level < 10 else 10
        next_requirement = self.level_requirements.get(next_level, interactions)

        progress = min(100, (interactions / next_requirement) * 100) if next_requirement > 0 else 100

        return {
            "level": current_level,
            "interactions": interactions,
            "next_level": next_level,
            "next_level_requirement": next_requirement,
            "progress": round(progress, 1),
            "benefit": self.level_benefits.get(current_level, ""),
            "is_max_level": current_level >= 10
        }

    def get_leaderboard(self, limit: int = 10) -> List[Dict]:
        """الحصول على لوحة المتصدرين"""
        users = []
        for username, stats in self.user_levels["user_stats"].items():
            users.append({
                "username": username,
                "level": stats["level"],
                "interactions": stats["interactions"]
            })

        # ترتيب حسب المستوى ثم التفاعلات
        users.sort(key=lambda x: (x["level"], x["interactions"]), reverse=True)
        return users[:limit]

    def cleanup_expired_vips(self):
        """تنظيف العضويات المنتهية"""
        expired_users = []
        current_time = datetime.now()

        for username, vip_info in self.vip_data["vip_members"].items():
            expiry_date = datetime.fromisoformat(vip_info["expiry_date"])
            if current_time > expiry_date:
                expired_users.append(username)

        for username in expired_users:
            del self.vip_data["vip_members"][username]

        if expired_users:
            self.save_vip_data()

        return expired_users

    def admin_add_vip(self, admin_username: str, target_username: str, days: int = 30) -> Dict:
        """إضافة عضوية VIP بواسطة المشرف (cut_e فقط)"""
        if admin_username != "cut_e":
            return {
                "success": False,
                "message": "❌ هذا الأمر مخصص لـ @cut_e فقط"
            }

        now = datetime.now()
        expiry_date = now + timedelta(days=days)

        # إضافة/تجديد العضوية
        self.vip_data["vip_members"][target_username] = {
            "expiry_date": expiry_date.isoformat(),
            "purchase_date": now.isoformat(),
            "gold_paid": 0,
            "added_by_admin": True,
            "admin": admin_username
        }

        # إضافة لسجل المشتريات
        self.vip_data["purchase_history"].append({
            "username": target_username,
            "gold_amount": 0,
            "purchase_date": now.isoformat(),
            "expiry_date": expiry_date.isoformat(),
            "admin_action": True,
            "admin": admin_username
        })

        self.save_vip_data()

        return {
            "success": True,
            "message": f"🎉 تم إضافة @{target_username} لـ VIP بواسطة @{admin_username}",
            "expiry_date": expiry_date.strftime("%Y-%m-%d"),
            "days": days
        }

    def admin_set_level(self, admin_username: str, target_username: str, new_level: int) -> Dict:
        """تعديل مستوى مستخدم بواسطة المشرف (cut_e فقط)"""
        if admin_username != "cut_e":
            return {
                "success": False,
                "message": "❌ هذا الأمر مخصص لـ @cut_e فقط"
            }

        if new_level < 1 or new_level > 10:
            return {
                "success": False,
                "message": "❌ المستوى يجب أن يكون بين 1 و 10"
            }

        # إنشاء بيانات المستخدم إذا لم تكن موجودة
        if target_username not in self.user_levels["user_stats"]:
            self.user_levels["user_stats"][target_username] = {
                "level": 1,
                "interactions": 0,
                "last_update": datetime.now().isoformat()
            }

        old_level = self.user_levels["user_stats"][target_username]["level"]
        old_interactions = self.user_levels["user_stats"][target_username]["interactions"]

        # تعديل المستوى والتفاعلات
        self.user_levels["user_stats"][target_username]["level"] = new_level
        # تعيين التفاعلات للحد الأدنى المطلوب للمستوى الجديد
        self.user_levels["user_stats"][target_username]["interactions"] = self.level_requirements.get(new_level, 0)
        self.user_levels["user_stats"][target_username]["last_update"] = datetime.now().isoformat()

        # إضافة لسجل التعديلات
        self.user_levels["level_history"].append({
            "username": target_username,
            "old_level": old_level,
            "new_level": new_level,
            "old_interactions": old_interactions,
            "new_interactions": self.user_levels["user_stats"][target_username]["interactions"],
            "timestamp": datetime.now().isoformat(),
            "admin_action": True,
            "admin": admin_username
        })

        self.save_user_levels()

        return {
            "success": True,
            "message": f"✅ تم تعديل مستوى @{target_username} من {old_level} إلى {new_level}",
            "old_level": old_level,
            "new_level": new_level,
            "benefit": self.level_benefits.get(new_level, "مستوى جديد!")
        }


# إنشاء مثيل عالمي
vip_system = VIPSystem()

# هذه الدالة يجب أن تكون جزءًا من بوت Highrise الرئيسي
# مثال توضيحي لكيفية استدعاء on_tip
# def on_tip(self, sender: User, receiver: User, tip: CurrencyItem | Item) -> None:
#     """معالج الإكراميات مع نظام VIP التلقائي"""
#     message = f"{sender.username} أرسل {tip.amount} 🎁 لـ {receiver.username}. شكراً جزيلاً! 🎁"
#     await self.highrise.chat(message)

#     # فحص إذا كان المرسل إليه هو البوت والمبلغ 100 أو أكثر
#     if receiver.username == "ليان" or receiver.username == "bot":  # أضف اسم البوت هنا
#         if hasattr(tip, 'amount') and tip.amount >= 100 and vip_system:
#             # إضافة VIP تلقائياً للمرسل
#             result = vip_system.purchase_vip(sender.username, tip.amount)
#             if result["success"]:
#                 await self.highrise.chat(f"🎉 تهانينا @{sender.username}!")
#                 await self.highrise.chat(f"👑 تم تفعيل عضوية VIP تلقائياً!")
#                 await self.highrise.chat(f"⏰ صالحة لمدة 30 يوم")

#                 # تحديث محفظة البوت
#                 wallet = vip_system.load_bot_wallet() # استخدام vip_system لتحميل المحفظة
#                 wallet['gold'] = wallet.get('gold', 0) + tip.amount
#                 vip_system.bot_wallet = wallet # تحديث المتغير في vip_system
#                 vip_system.save_bot_wallet()
#             else:
#                 await self.highrise.chat(f"⚠️ {result['message']}")
#         else:
#             # إضافة المبلغ لمحفظة البوت فقط
#             wallet = vip_system.load_bot_wallet() # استخدام vip_system لتحميل المحفظة
#             wallet['gold'] = wallet.get('gold', 0) + tip.amount
#             vip_system.bot_wallet = wallet # تحديث المتغير في vip_system
#             vip_system.save_bot_wallet()
#             await self.highrise.chat(f"💰 تم إضافة {tip.amount} غولد لمحفظة البوت")