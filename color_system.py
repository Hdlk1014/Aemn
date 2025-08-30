"""
نظام إدارة ألوان الدردشة للبوتة ليان
يتيح تغيير لون رسائل البوت باستخدام أكواد الألوان
"""

import json
import os
from typing import Dict, List, Optional

class ColorSystem:
    def __init__(self):
        self.colors_file = "bot_colors.json"
        self.colors_data = self.load_colors()
        self.current_color = self.colors_data.get("current_color", "")
        
        # الألوان الافتراضية - أكثر من 50 لون
        self.default_colors = {
            # ألوان أساسية
            "أحمر": "#FF0000",
            "أخضر": "#00FF00", 
            "أزرق": "#0000FF",
            "أصفر": "#FFFF00",
            "برتقالي": "#FFA500",
            "بنفسجي": "#800080",
            "وردي": "#FFC0CB",
            "أسود": "#000000",
            "أبيض": "#FFFFFF",
            "رمادي": "#808080",

            # ألوان متوسطة
            "فيروزي": "#40E0D0",
            "ذهبي": "#FFD700",
            "فضي": "#C0C0C0",
            "بني": "#A52A2A",
            "كحلي": "#000080",
            "زيتوني": "#808000",
            "قرمزي": "#DC143C",
            "لافندر": "#E6E6FA",
            "كريمي": "#FFFDD0",
            "خوخي": "#FFCBA4",

            # درجات الأحمر
            "أحمر فاتح": "#FF6B6B",
            "أحمر غامق": "#8B0000",
            "أحمر وردي": "#FF1493",
            "أحمر برتقالي": "#FF4500",
            "قرمزي فاتح": "#FF6347",
            "أحمر كرز": "#DE3163",
            "أحمر ياقوتي": "#E0115F",

            # درجات الأزرق
            "أزرق فاتح": "#87CEEB",
            "أزرق غامق": "#00008B",
            "أزرق سماوي": "#87CEFA",
            "أزرق ملكي": "#4169E1",
            "أزرق بحري": "#000080",
            "أزرق فيروزي": "#008B8B",
            "أزرق صافي": "#1E90FF",

            # درجات الأخضر
            "أخضر فاتح": "#90EE90",
            "أخضر غامق": "#006400",
            "أخضر ليموني": "#32CD32",
            "أخضر زمردي": "#50C878",
            "أخضر نعناعي": "#98FB98",
            "أخضر زيتوني": "#9ACD32",
            "أخضر غابات": "#228B22",

            # درجات الأصفر
            "أصفر فاتح": "#FFFFE0",
            "أصفر غامق": "#FFD700",
            "أصفر ليموني": "#FFFACD",
            "أصفر ذهبي": "#DAA520",
            "أصفر شمسي": "#FFF8DC",
            "أصفر كناري": "#FFFF99",

            # درجات البنفسجي والوردي
            "بنفسجي فاتح": "#DDA0DD",
            "بنفسجي غامق": "#4B0082",
            "وردي فاتح": "#FFB6C1",
            "وردي غامق": "#C71585",
            "وردي ساخن": "#FF69B4",
            "أرجواني": "#9370DB",
            "بنفسجي ملكي": "#663399",

            # ألوان طبيعية
            "بيج": "#F5F5DC",
            "قمحي": "#F5DEB3",
            "رملي": "#F4A460",
            "تان": "#D2B48C",
            "كستنائي": "#800000",
            "شوكولاتي": "#D2691E",
            "كاكاو": "#7B3F00",

            # ألوان معدنية
            "نحاسي": "#B87333",
            "برونزي": "#CD7F32",
            "بلاتيني": "#E5E4E2",
            "تيتانيوم": "#878681",
            "حديدي": "#71797E",

            # ألوان مائية
            "أكوا": "#00FFFF",
            "سيان": "#00FFFF",
            "تيل": "#008080",
            "بحري": "#003366",
            "لؤلؤي": "#EAE0C8",

            # ألوان دافئة
            "مرجاني": "#FF7F50",
            "سلموني": "#FA8072",
            "خوخي فاتح": "#FFDAB9",
            "مشمشي": "#FFCCCB",

            # ألوان باردة
            "نعناعي": "#F0FFFF",
            "ثلجي": "#FFFAFA",
            "جليدي": "#F0F8FF",

            # ألوان حيوية
            "نيون أخضر": "#39FF14",
            "نيون وردي": "#FF10F0",
            "نيون أزرق": "#1B03A3",
            "نيون أصفر": "#DFFF00",

            # ألوان كلاسيكية
            "عاجي": "#FFFFF0",
            "كتاني": "#FAF0E6",
            "دخاني": "#708090",
            "رصاصي": "#2F4F4F"
        }
        
        # إضافة الألوان الافتراضية إذا لم تكن موجودة
        self.ensure_default_colors()
        
    def load_colors(self) -> Dict:
        """تحميل بيانات الألوان"""
        try:
            if os.path.exists(self.colors_file):
                with open(self.colors_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل بيانات الألوان: {e}")
        
        return {
            "colors": {},
            "current_color": "",
            "color_history": []
        }
    
    def save_colors(self):
        """حفظ بيانات الألوان"""
        try:
            with open(self.colors_file, 'w', encoding='utf-8') as f:
                json.dump(self.colors_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ بيانات الألوان: {e}")
    
    def ensure_default_colors(self):
        """ضمان وجود الألوان الافتراضية"""
        if "colors" not in self.colors_data:
            self.colors_data["colors"] = {}
        
        updated = False
        for color_name, color_code in self.default_colors.items():
            if color_name not in self.colors_data["colors"]:
                self.colors_data["colors"][color_name] = color_code
                updated = True
        
        if updated:
            self.save_colors()
    
    def add_color(self, color_name: str, color_code: str, admin: str) -> Dict:
        """إضافة لون جديد - فقط للمستخدمين المصرح لهم"""
        # التحقق من صحة كود اللون
        if not color_code.startswith("#") or len(color_code) != 7:
            return {
                "success": False,
                "message": "❌ كود اللون يجب أن يكون بصيغة #RRGGBB (مثال: #FF0000)"
            }
        
        # فحص إذا كان اللون موجود
        if color_name in self.colors_data["colors"]:
            return {
                "success": False,
                "message": f"⚠️ اللون '{color_name}' موجود بالفعل بالكود {self.colors_data['colors'][color_name]}"
            }
        
        # إضافة اللون الجديد
        self.colors_data["colors"][color_name] = color_code
        
        # إضافة لسجل التاريخ
        if "color_history" not in self.colors_data:
            self.colors_data["color_history"] = []
        
        self.colors_data["color_history"].append({
            "action": "add_color",
            "color_name": color_name,
            "color_code": color_code,
            "admin": admin,
            "timestamp": self.get_current_time()
        })
        
        self.save_colors()
        
        return {
            "success": True,
            "message": f"✅ تم إضافة اللون '{color_name}' بالكود {color_code}",
            "color_name": color_name,
            "color_code": color_code
        }
    
    def set_color(self, color_name: str, admin: str) -> Dict:
        """تعيين لون الدردشة الحالي"""
        if color_name not in self.colors_data["colors"]:
            return {
                "success": False,
                "message": f"❌ اللون '{color_name}' غير موجود. استخدم 'قائمة الألوان' لرؤية الألوان المتاحة"
            }
        
        old_color = self.current_color
        self.current_color = self.colors_data["colors"][color_name]
        self.colors_data["current_color"] = self.current_color
        
        # إضافة لسجل التاريخ
        if "color_history" not in self.colors_data:
            self.colors_data["color_history"] = []
        
        self.colors_data["color_history"].append({
            "action": "change_color",
            "old_color": old_color,
            "new_color": self.current_color,
            "color_name": color_name,
            "admin": admin,
            "timestamp": self.get_current_time()
        })
        
        self.save_colors()
        
        return {
            "success": True,
            "message": f"🎨 تم تغيير لون الدردشة إلى '{color_name}' ({self.current_color})",
            "color_name": color_name,
            "color_code": self.current_color
        }
    
    def remove_color(self, color_name: str) -> Dict:
        """إزالة لون - لا يمكن حذف الألوان الافتراضية"""
        if color_name not in self.colors_data["colors"]:
            return {
                "success": False,
                "message": f"❌ اللون '{color_name}' غير موجود"
            }
        
        # منع حذف الألوان الافتراضية
        if color_name in self.default_colors:
            return {
                "success": False,
                "message": f"⛔ لا يمكن حذف اللون الافتراضي '{color_name}'"
            }
        
        removed_code = self.colors_data["colors"][color_name]
        del self.colors_data["colors"][color_name]
        
        # إذا كان هذا اللون هو المستخدم حالياً، إعادة تعيين إلى فارغ
        if self.current_color == removed_code:
            self.current_color = ""
            self.colors_data["current_color"] = ""
        
        self.save_colors()
        
        return {
            "success": True,
            "message": f"✅ تم حذف اللون '{color_name}' ({removed_code})"
        }
    
    def get_colors_list(self) -> Dict:
        """الحصول على قائمة الألوان المتاحة"""
        colors_list = []
        for name, code in self.colors_data["colors"].items():
            is_current = code == self.current_color
            colors_list.append({
                "name": name,
                "code": code,
                "is_current": is_current
            })
        
        return {
            "colors": colors_list,
            "current_color": self.current_color,
            "total_colors": len(colors_list)
        }
    
    def format_message(self, message: str) -> str:
        """تنسيق الرسالة بإضافة كود اللون"""
        if self.current_color:
            return f"<{self.current_color}>{message}"
        return message
    
    def reset_color(self, admin: str) -> Dict:
        """إعادة تعيين اللون إلى الافتراضي (بدون لون)"""
        old_color = self.current_color
        self.current_color = ""
        self.colors_data["current_color"] = ""
        
        # إضافة لسجل التاريخ
        if "color_history" not in self.colors_data:
            self.colors_data["color_history"] = []
        
        self.colors_data["color_history"].append({
            "action": "reset_color",
            "old_color": old_color,
            "admin": admin,
            "timestamp": self.get_current_time()
        })
        
        self.save_colors()
        
        return {
            "success": True,
            "message": "🔄 تم إعادة تعيين لون الدردشة إلى الافتراضي"
        }
    
    def get_current_time(self) -> str:
        """الحصول على الوقت الحالي"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def is_valid_color_code(self, color_code: str) -> bool:
        """التحقق من صحة كود اللون"""
        if not color_code.startswith("#"):
            return False
        if len(color_code) != 7:
            return False
        try:
            int(color_code[1:], 16)
            return True
        except ValueError:
            return False

# إنشاء مثيل عالمي
color_system = ColorSystem()