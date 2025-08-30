
"""
نظام إدارة الأوامر الخارجي للبوتة ليان
يتيح تعديل الأوامر والإعدادات دون تعديل الكود مباشرة
"""

import json
import os
from typing import Dict, Any, List, Optional

class CommandManager:
    def __init__(self):
        self.config_file = "command_config.json"
        self.config = self.load_config()
        
    def load_config(self) -> Dict[str, Any]:
        """تحميل إعدادات الأوامر من الملف"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # إنشاء ملف إعدادات افتراضي
                default_config = {
                    "commands": {
                        "تسس": {
                            "enabled": True,
                            "emote": "emote-snake",
                            "message": "🐍 {user} افعى {target}! تسسسس 🐍",
                            "restricted": True,
                            "cooldown": 5,
                            "description": "تنفيذ حركة الأفعى على المستخدم المحدد"
                        },
                        "بوكس": {
                            "enabled": True,
                            "user_emote": "emote-superpunch",
                            "target_emote": "emoji-dizzy",
                            "target_emote_repeat": 2,
                            "target_emote_delay": 4.1,
                            "message": "🥊 {user} لكم {target} بقوة! KO! 💫🥴",
                            "restricted": True,
                            "cooldown": 10,
                            "description": "ملاكمة المستخدم المحدد"
                        },
                        "اسحر": {
                            "enabled": True,
                            "user_emote": "emote-pose7",
                            "duration": 20,
                            "height_offset": 8.0,
                            "radius": 3.0,
                            "speed": 0.5,
                            "update_interval": 0.5,
                            "message": "🧙‍♂️ {user} يستخدم السحر على {target}! ✨🔮",
                            "restricted": True,
                            "cooldown": 30,
                            "description": "استخدام السحر لتحريك المستخدم نفسياً"
                        }
                    },
                    "teleport": {
                        "double_click_enabled": True,
                        "click_timeout": 2.0,
                        "distance_threshold": 1.0,
                        "allowed_users": ["cut_e"],
                        "teleport_emotes": ["emote-teleporting", "emote-magic", "emote-float", "dance-tiktok10"],
                        "success_message": "⚡ {user} استخدم التليبورت السريع! 🌟"
                    },
                    "hearts": {
                        "h_command": {
                            "enabled": True,
                            "amount": 20,
                            "delay": 0.05,
                            "message": "💕 تم إرسال {amount} قلب لـ {target}!",
                            "restricted": True
                        },
                        "r_command": {
                            "enabled": True,
                            "delay": 0.1,
                            "message": "💖 تم إرسال القلوب لـ {count} مستخدم بواسطة {user}!"
                        }
                    },
                    "positions": {
                        "وسط": {"x": 7, "y": 5.5, "z": 15},
                        "فوق": {"x": 10, "y": 15.25, "z": 7},
                        "تحت": {"x": 2, "y": 0, "z": 13},
                        "k2": {"x": 10.5, "y": 12.9, "z": 3.5}
                    },
                    "swing": {
                        "enabled": True,
                        "positions_count": 3,
                        "position_delay": 0.3,
                        "cycle_delay": 0.2,
                        "status_interval": 10,
                        "message": "🎢 {target} استمتع بالأرجحة! العدد: {count}",
                        "restricted": True
                    },
                    "freeze": {
                        "enabled": True,
                        "check_interval": 0.5,
                        "distance_tolerance": 0.5,
                        "restricted": True
                    },
                    "floss": {
                        "enabled": True,
                        "duration": 21.329661,
                        "auto_restart": True,
                        "delay_after_error": 25
                    },
                    "general": {
                        "bot_home_position": {"x": 17.0, "y": 0.0, "z": 22.5},
                        "default_emote_duration": 3.0,
                        "max_connection_retries": 10,
                        "reconnect_delay_base": 10
                    }
                }
                self.save_config(default_config)
                return default_config
        except Exception as e:
            print(f"خطأ في تحميل إعدادات الأوامر: {e}")
            return {}
    
    def save_config(self, config: Dict = None):
        """حفظ إعدادات الأوامر في الملف"""
        try:
            if config is None:
                config = self.config
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            print("✅ تم حفظ إعدادات الأوامر بنجاح")
        except Exception as e:
            print(f"خطأ في حفظ إعدادات الأوامر: {e}")
    
    def get_command_config(self, command: str) -> Dict[str, Any]:
        """الحصول على إعدادات أمر معين"""
        return self.config.get("commands", {}).get(command, {})
    
    def get_teleport_config(self) -> Dict[str, Any]:
        """الحصول على إعدادات التليبورت"""
        return self.config.get("teleport", {})
    
    def get_hearts_config(self) -> Dict[str, Any]:
        """الحصول على إعدادات القلوب"""
        return self.config.get("hearts", {})
    
    def get_positions_config(self) -> Dict[str, Any]:
        """الحصول على إعدادات المواقع"""
        return self.config.get("positions", {})
    
    def get_general_config(self) -> Dict[str, Any]:
        """الحصول على الإعدادات العامة"""
        return self.config.get("general", {})
    
    def update_command_config(self, command: str, new_config: Dict[str, Any]) -> bool:
        """تحديث إعدادات أمر معين"""
        try:
            if "commands" not in self.config:
                self.config["commands"] = {}
            
            if command not in self.config["commands"]:
                self.config["commands"][command] = {}
            
            self.config["commands"][command].update(new_config)
            self.save_config()
            return True
        except Exception as e:
            print(f"خطأ في تحديث إعدادات الأمر {command}: {e}")
            return False
    
    def update_teleport_config(self, new_config: Dict[str, Any]) -> bool:
        """تحديث إعدادات التليبورت"""
        try:
            if "teleport" not in self.config:
                self.config["teleport"] = {}
            
            self.config["teleport"].update(new_config)
            self.save_config()
            return True
        except Exception as e:
            print(f"خطأ في تحديث إعدادات التليبورت: {e}")
            return False
    
    def toggle_command(self, command: str) -> bool:
        """تفعيل/إيقاف أمر معين"""
        try:
            if command in self.config.get("commands", {}):
                current_status = self.config["commands"][command].get("enabled", True)
                self.config["commands"][command]["enabled"] = not current_status
                self.save_config()
                return not current_status
            return False
        except Exception as e:
            print(f"خطأ في تبديل حالة الأمر {command}: {e}")
            return False
    
    def add_position(self, name: str, x: float, y: float, z: float) -> bool:
        """إضافة موقع جديد"""
        try:
            if "positions" not in self.config:
                self.config["positions"] = {}
            
            self.config["positions"][name] = {"x": x, "y": y, "z": z}
            self.save_config()
            return True
        except Exception as e:
            print(f"خطأ في إضافة الموقع {name}: {e}")
            return False
    
    def remove_position(self, name: str) -> bool:
        """حذف موقع"""
        try:
            if name in self.config.get("positions", {}):
                del self.config["positions"][name]
                self.save_config()
                return True
            return False
        except Exception as e:
            print(f"خطأ في حذف الموقع {name}: {e}")
            return False
    
    def get_all_commands(self) -> List[str]:
        """الحصول على قائمة بجميع الأوامر"""
        return list(self.config.get("commands", {}).keys())
    
    def get_command_status(self, command: str) -> bool:
        """فحص حالة أمر معين"""
        return self.config.get("commands", {}).get(command, {}).get("enabled", True)
    
    def is_command_restricted(self, command: str) -> bool:
        """فحص إذا كان الأمر محدود للمستخدمين المخولين"""
        return self.config.get("commands", {}).get(command, {}).get("restricted", False)
    
    def get_command_cooldown(self, command: str) -> int:
        """الحصول على وقت انتظار الأمر"""
        return self.config.get("commands", {}).get(command, {}).get("cooldown", 0)
    
    def export_config(self, filename: str = None) -> bool:
        """تصدير الإعدادات لملف خارجي"""
        try:
            if not filename:
                from datetime import datetime
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"command_config_backup_{timestamp}.json"
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            
            return True
        except Exception as e:
            print(f"خطأ في تصدير الإعدادات: {e}")
            return False
    
    def import_config(self, filename: str) -> bool:
        """استيراد الإعدادات من ملف خارجي"""
        try:
            if not os.path.exists(filename):
                return False
            
            with open(filename, 'r', encoding='utf-8') as f:
                imported_config = json.load(f)
            
            # دمج الإعدادات المستوردة مع الموجودة
            self.config.update(imported_config)
            self.save_config()
            return True
        except Exception as e:
            print(f"خطأ في استيراد الإعدادات: {e}")
            return False

# إنشاء مثيل عالمي
command_manager = CommandManager()
