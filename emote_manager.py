
import json
import os
from typing import Dict, Any, List

class EmoteManager:
    def __init__(self):
        self.custom_emotes_file = "custom_emotes.json"
        self.custom_emotes = self.load_custom_emotes()
        
    def load_custom_emotes(self) -> Dict[str, Any]:
        """تحميل الحركات المخصصة"""
        try:
            if os.path.exists(self.custom_emotes_file):
                with open(self.custom_emotes_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل الحركات المخصصة: {e}")
        return {}
    
    def save_custom_emotes(self):
        """حفظ الحركات المخصصة"""
        try:
            with open(self.custom_emotes_file, 'w', encoding='utf-8') as f:
                json.dump(self.custom_emotes, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ الحركات المخصصة: {e}")
    
    def add_emote(self, name: str, value: str, time: float, added_by: str) -> Dict[str, Any]:
        """إضافة حركة جديدة"""
        try:
            # التحقق من عدم وجود الحركة مسبقاً
            if name in self.custom_emotes:
                return {
                    "success": False,
                    "message": f"❌ الحركة '{name}' موجودة بالفعل"
                }
            
            # إضافة الحركة الجديدة
            self.custom_emotes[name] = {
                "value": value,
                "time": time,
                "added_by": added_by,
                "added_date": "2024-01-01"  # يمكن استخدام datetime هنا
            }
            
            self.save_custom_emotes()
            
            return {
                "success": True,
                "message": f"✅ تم إضافة الحركة '{name}' بنجاح",
                "emote": {
                    "name": name,
                    "value": value,
                    "time": time
                }
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في إضافة الحركة: {e}"
            }
    
    def remove_emote(self, name: str, removed_by: str) -> Dict[str, Any]:
        """حذف حركة مخصصة"""
        try:
            if name not in self.custom_emotes:
                return {
                    "success": False,
                    "message": f"❌ الحركة '{name}' غير موجودة"
                }
            
            del self.custom_emotes[name]
            self.save_custom_emotes()
            
            return {
                "success": True,
                "message": f"✅ تم حذف الحركة '{name}' بنجاح"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في حذف الحركة: {e}"
            }
    
    def edit_emote(self, name: str, new_value: str = None, new_time: float = None, edited_by: str = None) -> Dict[str, Any]:
        """تعديل حركة موجودة"""
        try:
            if name not in self.custom_emotes:
                return {
                    "success": False,
                    "message": f"❌ الحركة '{name}' غير موجودة"
                }
            
            # تحديث القيم الجديدة
            if new_value:
                self.custom_emotes[name]["value"] = new_value
            if new_time:
                self.custom_emotes[name]["time"] = new_time
            if edited_by:
                self.custom_emotes[name]["last_edited_by"] = edited_by
                
            self.save_custom_emotes()
            
            return {
                "success": True,
                "message": f"✅ تم تعديل الحركة '{name}' بنجاح",
                "emote": self.custom_emotes[name]
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في تعديل الحركة: {e}"
            }
    
    def get_emote(self, name: str) -> Dict[str, Any]:
        """الحصول على معلومات حركة"""
        return self.custom_emotes.get(name)
    
    def list_emotes(self) -> List[str]:
        """قائمة بجميع الحركات المخصصة"""
        return list(self.custom_emotes.keys())
    
    def get_all_emotes(self) -> Dict[str, Any]:
        """الحصول على جميع الحركات مع معلوماتها"""
        return self.custom_emotes.copy()
    
    def merge_with_default_emotes(self, default_emotes: Dict) -> Dict[str, Any]:
        """دمج الحركات المخصصة مع الافتراضية"""
        # نسخ الحركات الافتراضية
        merged_emotes = default_emotes.copy()
        
        # إضافة الحركات المخصصة
        for name, data in self.custom_emotes.items():
            merged_emotes[name] = {
                "value": data["value"],
                "time": data["time"]
            }
        
        return merged_emotes
    
    def backup_emotes(self, filename: str = None) -> Dict[str, Any]:
        """نسخ احتياطي للحركات"""
        try:
            if not filename:
                filename = f"emotes_backup_{int(time.time())}.json"
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.custom_emotes, f, ensure_ascii=False, indent=2)
            
            return {
                "success": True,
                "message": f"✅ تم إنشاء نسخة احتياطية: {filename}",
                "filename": filename
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في النسخ الاحتياطي: {e}"
            }

# إنشاء مثيل عالمي
emote_manager = EmoteManager()
