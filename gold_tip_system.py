"""
نظام إرسال الغولد المبسط للبوتة ليان
النظام الجديد - إدارة محسنة وأكثر أماناً
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class GoldTipSystem:
    def __init__(self):
        self.authorized_file = "gold_authorized_users.json"
        self.authorized_users = self.load_authorized_users()

    def load_authorized_users(self) -> List[str]:
        """تحميل قائمة المستخدمين المخولين لإرسال الغولد"""
        try:
            if os.path.exists(self.authorized_file):
                with open(self.authorized_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get("authorized_users", [])
        except Exception as e:
            print(f"خطأ في تحميل المستخدمين المخولين: {e}")

        # قائمة افتراضية - فقط cut_e كمشرف أساسي
        default_users = []
        self.save_authorized_users(default_users)
        return default_users

    def save_authorized_users(self, users: List[str] = None):
        """حفظ قائمة المستخدمين المخولين"""
        try:
            if users is None:
                users = self.authorized_users

            data = {
                "authorized_users": users,
                "last_updated": datetime.now().isoformat(),
                "updated_by": "system"
            }

            with open(self.authorized_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ المستخدمين المخولين: {e}")

    def is_authorized(self, username: str) -> bool:
        """فحص إذا كان المستخدم مخول لإرسال الغولد"""
        # cut_e هو المشرف الأساسي دائماً
        if username == "cut_e":
            return True
        return username in self.authorized_users

    def add_authorized_user(self, username: str, admin: str) -> Dict:
        """إضافة مستخدم مخول - فقط cut_e يمكنه ذلك"""
        if admin != "cut_e":
            return {
                "success": False,
                "message": "⛔ فقط cut_e يمكنه إضافة مستخدمين مخولين"
            }

        if username == "cut_e":
            return {
                "success": False,
                "message": "⚠️ cut_e مخول بالفعل كمشرف أساسي"
            }

        if username in self.authorized_users:
            return {
                "success": False,
                "message": f"⚠️ @{username} مخول بالفعل"
            }

        self.authorized_users.append(username)
        self.save_authorized_users()

        return {
            "success": True,
            "message": f"✅ تم إضافة @{username} لقائمة المخولين بإرسال الغولد",
            "user": username
        }

    def remove_authorized_user(self, username: str, admin: str) -> Dict:
        """حذف مستخدم مخول - فقط cut_e يمكنه ذلك"""
        if admin != "cut_e":
            return {
                "success": False,
                "message": "⛔ فقط cut_e يمكنه حذف المستخدمين المخولين"
            }

        if username == "cut_e":
            return {
                "success": False,
                "message": "⛔ لا يمكن حذف cut_e من المخولين"
            }

        if username not in self.authorized_users:
            return {
                "success": False,
                "message": f"❌ @{username} ليس في قائمة المخولين"
            }

        self.authorized_users.remove(username)
        self.save_authorized_users()

        return {
            "success": True,
            "message": f"✅ تم حذف @{username} من قائمة المخولين",
            "user": username
        }

    def get_authorized_users_list(self) -> List[str]:
        """الحصول على قائمة المستخدمين المخولين"""
        # إضافة cut_e كمشرف أساسي دائماً
        all_authorized = ["cut_e"] + self.authorized_users
        return list(set(all_authorized))  # إزالة التكرار

    def get_authorized_count(self) -> int:
        """عدد المستخدمين المخولين"""
        return len(self.get_authorized_users_list())

# إنشاء مثيل عالمي
gold_tip_system = GoldTipSystem()