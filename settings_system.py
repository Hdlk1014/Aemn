
import json
import os
from typing import Dict, Any, List
from datetime import datetime

class SettingsSystem:
    def __init__(self):
        self.settings_file = "bot_settings.json"
        self.settings = self.load_settings()
        
    def load_settings(self) -> Dict[str, Any]:
        """تحميل إعدادات البوت"""
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل الإعدادات: {e}")
            
        # الإعدادات الافتراضية
        default_settings = {
            "commands": {
                "attack": {
                    "enabled": True,
                    "single_round": True,
                    "cooldown": 30,
                    "description": "أمر الهجوم"
                },
                "follow": {
                    "enabled": True,
                    "require_name_mention": True,
                    "admin_only": False,
                    "description": "أمر التتبع"
                },
                "stop_follow": {
                    "enabled": True,
                    "all_users_allowed": True,
                    "description": "أمر إيقاف التتبع"
                },
                "hearts": {
                    "enabled": True,
                    "amount": 20,
                    "delay": 0.05,
                    "description": "أمر إرسال القلوب"
                },
                "teleport": {
                    "enabled": True,
                    "triple_click": True,
                    "timeout": 3.0,
                    "description": "أوامر النقل"
                },
                "questions": {
                    "enabled": True,
                    "timeout": 30,
                    "auto_mode": False,
                    "description": "نظام الأسئلة"
                }
            },
            "systems": {
                "vip": {
                    "enabled": True,
                    "auto_activate": True,
                    "cost": 100,
                    "duration_days": 30
                },
                "colors": {
                    "enabled": True,
                    "user_custom": True,
                    "total_colors": 60
                },
                "ai_brain": {
                    "enabled": True,
                    "learning_mode": True,
                    "auto_responses": True
                },
                "admin_system": {
                    "enabled": True,
                    "auto_permissions": True
                }
            },
            "bot_behavior": {
                "auto_greet": True,
                "auto_floss": True,
                "response_delay": 0.5,
                "max_retries": 10,
                "home_position": {"x": 17.0, "y": 0.0, "z": 22.5}
            },
            "security": {
                "spam_protection": True,
                "command_cooldown": 2,
                "max_commands_per_minute": 10
            }
        }
        
        self.save_settings(default_settings)
        return default_settings
    
    def save_settings(self, settings: Dict = None):
        """حفظ الإعدادات"""
        try:
            if settings is None:
                settings = self.settings
                
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(settings, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ الإعدادات: {e}")
    
    def get_setting(self, category: str, setting: str = None) -> Any:
        """الحصول على إعداد معين"""
        try:
            if setting is None:
                return self.settings.get(category, {})
            return self.settings.get(category, {}).get(setting)
        except Exception:
            return None
    
    def update_setting(self, category: str, setting: str, value: Any, updated_by: str) -> Dict[str, Any]:
        """تحديث إعداد معين"""
        try:
            if category not in self.settings:
                self.settings[category] = {}
            
            old_value = self.settings[category].get(setting)
            self.settings[category][setting] = value
            
            # تسجيل التغيير
            if "change_history" not in self.settings:
                self.settings["change_history"] = []
            
            self.settings["change_history"].append({
                "category": category,
                "setting": setting,
                "old_value": old_value,
                "new_value": value,
                "updated_by": updated_by,
                "timestamp": datetime.now().isoformat()
            })
            
            self.save_settings()
            
            return {
                "success": True,
                "message": f"✅ تم تحديث {category}.{setting} إلى {value}",
                "old_value": old_value,
                "new_value": value
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في تحديث الإعداد: {e}"
            }
    
    def toggle_setting(self, category: str, setting: str, updated_by: str) -> Dict[str, Any]:
        """تبديل حالة إعداد boolean"""
        try:
            current_value = self.get_setting(category, setting)
            if not isinstance(current_value, bool):
                return {
                    "success": False,
                    "message": "❌ هذا الإعداد ليس من نوع تشغيل/إيقاف"
                }
            
            new_value = not current_value
            return self.update_setting(category, setting, new_value, updated_by)
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في تبديل الإعداد: {e}"
            }
    
    def reset_category(self, category: str, updated_by: str) -> Dict[str, Any]:
        """إعادة تعيين فئة إعدادات للقيم الافتراضية"""
        try:
            # تحميل الإعدادات الافتراضية
            default_settings = self.load_settings()
            
            if category in default_settings:
                self.settings[category] = default_settings[category].copy()
                self.save_settings()
                
                return {
                    "success": True,
                    "message": f"✅ تم إعادة تعيين إعدادات {category} للقيم الافتراضية"
                }
            else:
                return {
                    "success": False,
                    "message": f"❌ فئة الإعدادات {category} غير موجودة"
                }
                
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في إعادة التعيين: {e}"
            }
    
    def export_settings(self, filename: str = None) -> Dict[str, Any]:
        """تصدير الإعدادات لملف خارجي"""
        try:
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"bot_settings_backup_{timestamp}.json"
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, ensure_ascii=False, indent=2)
            
            return {
                "success": True,
                "message": f"✅ تم تصدير الإعدادات إلى {filename}",
                "filename": filename
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في التصدير: {e}"
            }
    
    def import_settings(self, filename: str) -> Dict[str, Any]:
        """استيراد الإعدادات من ملف خارجي"""
        try:
            if not os.path.exists(filename):
                return {
                    "success": False,
                    "message": f"❌ الملف {filename} غير موجود"
                }
            
            with open(filename, 'r', encoding='utf-8') as f:
                imported_settings = json.load(f)
            
            # دمج الإعدادات
            self.settings.update(imported_settings)
            self.save_settings()
            
            return {
                "success": True,
                "message": f"✅ تم استيراد الإعدادات من {filename}"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في الاستيراد: {e}"
            }
    
    def get_all_settings(self) -> Dict[str, Any]:
        """الحصول على جميع الإعدادات"""
        return self.settings.copy()
    
    def search_settings(self, keyword: str) -> List[Dict[str, Any]]:
        """البحث في الإعدادات"""
        results = []
        keyword_lower = keyword.lower()
        
        for category, settings in self.settings.items():
            if isinstance(settings, dict):
                for setting, value in settings.items():
                    if (keyword_lower in category.lower() or 
                        keyword_lower in setting.lower() or 
                        keyword_lower in str(value).lower()):
                        results.append({
                            "category": category,
                            "setting": setting,
                            "value": value
                        })
        
        return results

# إنشاء مثيل عالمي
settings_system = SettingsSystem()
