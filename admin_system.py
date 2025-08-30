
import json
import os
from typing import List, Dict, Any
from datetime import datetime

class AdminSystem:
    def __init__(self):
        self.admins_file = "bot_admins.json"
        self.admins_data = self.load_admins_data()
        
    def load_admins_data(self) -> Dict[str, Any]:
        """تحميل بيانات المشرفين"""
        try:
            if os.path.exists(self.admins_file):
                with open(self.admins_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل بيانات المشرفين: {e}")
            
        # البيانات الافتراضية
        default_data = {
            "super_admin": "cut_e",  # المشرف الأعلى
            "admins": [],  # قائمة المشرفين
            "admin_history": []  # تاريخ إضافة/حذف المشرفين
        }
        self.save_admins_data(default_data)
        return default_data
    
    def save_admins_data(self, data: Dict = None):
        """حفظ بيانات المشرفين"""
        try:
            if data is None:
                data = self.admins_data
                
            with open(self.admins_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ بيانات المشرفين: {e}")
    
    def add_admin(self, admin_username: str, added_by: str) -> Dict[str, Any]:
        """إضافة مشرف جديد"""
        try:
            # التحقق من صلاحية المُضيف
            if added_by != self.admins_data["super_admin"]:
                return {
                    "success": False,
                    "message": "❌ فقط المشرف الأعلى يمكنه إضافة مشرفين جدد"
                }
            
            # التحقق من عدم وجود المشرف مسبقاً
            if admin_username in self.admins_data["admins"]:
                return {
                    "success": False,
                    "message": f"⚠️ @{admin_username} مشرف بالفعل"
                }
            
            # إضافة المشرف
            self.admins_data["admins"].append(admin_username)
            
            # تسجيل العملية
            self.admins_data["admin_history"].append({
                "action": "add",
                "admin": admin_username,
                "by": added_by,
                "timestamp": datetime.now().isoformat()
            })
            
            self.save_admins_data()
            
            return {
                "success": True,
                "message": f"✅ تم إضافة @{admin_username} كمشرف للبوت",
                "admin": admin_username,
                "total_admins": len(self.admins_data["admins"])
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في إضافة المشرف: {e}"
            }
    
    def remove_admin(self, admin_username: str, removed_by: str) -> Dict[str, Any]:
        """حذف مشرف"""
        try:
            # التحقق من صلاحية المُحذِف
            if removed_by != self.admins_data["super_admin"]:
                return {
                    "success": False,
                    "message": "❌ فقط المشرف الأعلى يمكنه حذف المشرفين"
                }
            
            # التحقق من وجود المشرف
            if admin_username not in self.admins_data["admins"]:
                return {
                    "success": False,
                    "message": f"❌ @{admin_username} ليس مشرفاً"
                }
            
            # حذف المشرف
            self.admins_data["admins"].remove(admin_username)
            
            # تسجيل العملية
            self.admins_data["admin_history"].append({
                "action": "remove",
                "admin": admin_username,
                "by": removed_by,
                "timestamp": datetime.now().isoformat()
            })
            
            self.save_admins_data()
            
            return {
                "success": True,
                "message": f"✅ تم حذف @{admin_username} من المشرفين",
                "admin": admin_username,
                "total_admins": len(self.admins_data["admins"])
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في حذف المشرف: {e}"
            }
    
    def is_admin(self, username: str) -> bool:
        """فحص إذا كان المستخدم مشرف"""
        return (username == self.admins_data["super_admin"] or 
                username in self.admins_data["admins"])
    
    def is_super_admin(self, username: str) -> bool:
        """فحص إذا كان المستخدم هو المشرف الأعلى"""
        return username == self.admins_data["super_admin"]
    
    def get_admins_list(self) -> List[str]:
        """الحصول على قائمة المشرفين"""
        return self.admins_data["admins"].copy()
    
    def get_admin_info(self, username: str) -> Dict[str, Any]:
        """الحصول على معلومات مشرف"""
        if username == self.admins_data["super_admin"]:
            return {
                "username": username,
                "role": "super_admin",
                "title": "المشرف الأعلى",
                "permissions": "جميع الصلاحيات"
            }
        elif username in self.admins_data["admins"]:
            return {
                "username": username,
                "role": "admin",
                "title": "مشرف",
                "permissions": "جميع الصلاحيات عدا إدارة المشرفين"
            }
        else:
            return None
    
    def get_admin_stats(self) -> Dict[str, Any]:
        """الحصول على إحصائيات المشرفين"""
        return {
            "super_admin": self.admins_data["super_admin"],
            "total_admins": len(self.admins_data["admins"]),
            "admins_list": self.admins_data["admins"],
            "total_operations": len(self.admins_data["admin_history"])
        }

# إنشاء مثيل عالمي
admin_system = AdminSystem()
