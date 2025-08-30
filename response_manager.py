
"""
نظام إدارة الردود التفاعلي للبوتة ليان
يتيح إضافة وحذف وتعديل الردود عبر الأوامر
"""

import json
import os
import random
from typing import Dict, List, Optional

class ResponseManager:
    def __init__(self):
        self.responses_file = "custom_responses.json"
        self.custom_responses = self.load_custom_responses()
        
    def load_custom_responses(self) -> Dict:
        """تحميل الردود المخصصة من الملف"""
        try:
            if os.path.exists(self.responses_file):
                with open(self.responses_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # إنشاء ملف افتراضي
                default_responses = {
                    "triggers": {},  # الكلمات المفتاحية والردود
                    "categories": {   # تصنيف الردود
                        "تحية": {},
                        "مشاعر": {},
                        "طعام": {},
                        "ألوان": {},
                        "عام": {}
                    },
                    "admin_responses": {},  # ردود خاصة بالإدارة
                    "user_specific": {}     # ردود خاصة بمستخدمين معينين
                }
                self.save_custom_responses(default_responses)
                return default_responses
        except Exception as e:
            print(f"خطأ في تحميل الردود المخصصة: {e}")
            return {"triggers": {}, "categories": {}, "admin_responses": {}, "user_specific": {}}
    
    def save_custom_responses(self, responses: Dict = None):
        """حفظ الردود المخصصة في الملف"""
        try:
            if responses is None:
                responses = self.custom_responses
            
            with open(self.responses_file, 'w', encoding='utf-8') as f:
                json.dump(responses, f, ensure_ascii=False, indent=2)
            print("✅ تم حفظ الردود المخصصة بنجاح")
        except Exception as e:
            print(f"خطأ في حفظ الردود المخصصة: {e}")
    
    def add_response(self, trigger: str, response: str, category: str = "عام", user: str = None) -> bool:
        """إضافة رد جديد"""
        try:
            trigger = trigger.lower().strip()
            
            # إضافة للتريجرز الرئيسية
            if trigger not in self.custom_responses["triggers"]:
                self.custom_responses["triggers"][trigger] = []
            
            self.custom_responses["triggers"][trigger].append(response)
            
            # إضافة للفئة المحددة
            if category not in self.custom_responses["categories"]:
                self.custom_responses["categories"][category] = {}
            
            if trigger not in self.custom_responses["categories"][category]:
                self.custom_responses["categories"][category][trigger] = []
            
            self.custom_responses["categories"][category][trigger].append(response)
            
            # إضافة للمستخدم المحدد إذا كان مذكوراً
            if user:
                if user not in self.custom_responses["user_specific"]:
                    self.custom_responses["user_specific"][user] = {}
                if trigger not in self.custom_responses["user_specific"][user]:
                    self.custom_responses["user_specific"][user][trigger] = []
                self.custom_responses["user_specific"][user][trigger].append(response)
            
            self.save_custom_responses()
            return True
        except Exception as e:
            print(f"خطأ في إضافة الرد: {e}")
            return False
    
    def remove_response(self, trigger: str, response_text: str = None) -> bool:
        """حذف رد معين أو جميع ردود التريجر"""
        try:
            trigger = trigger.lower().strip()
            
            if trigger not in self.custom_responses["triggers"]:
                return False
            
            if response_text:
                # حذف رد محدد
                if response_text in self.custom_responses["triggers"][trigger]:
                    self.custom_responses["triggers"][trigger].remove(response_text)
                    
                    # حذف من الفئات أيضاً
                    for category in self.custom_responses["categories"]:
                        if trigger in self.custom_responses["categories"][category]:
                            if response_text in self.custom_responses["categories"][category][trigger]:
                                self.custom_responses["categories"][category][trigger].remove(response_text)
                    
                    # حذف من الردود الخاصة بالمستخدمين
                    for user in self.custom_responses["user_specific"]:
                        if trigger in self.custom_responses["user_specific"][user]:
                            if response_text in self.custom_responses["user_specific"][user][trigger]:
                                self.custom_responses["user_specific"][user][trigger].remove(response_text)
                    
                    # تنظيف القوائم الفارغة
                    if not self.custom_responses["triggers"][trigger]:
                        del self.custom_responses["triggers"][trigger]
            else:
                # حذف جميع ردود التريجر
                del self.custom_responses["triggers"][trigger]
                
                # حذف من الفئات
                for category in self.custom_responses["categories"]:
                    if trigger in self.custom_responses["categories"][category]:
                        del self.custom_responses["categories"][category][trigger]
                
                # حذف من الردود الخاصة بالمستخدمين
                for user in self.custom_responses["user_specific"]:
                    if trigger in self.custom_responses["user_specific"][user]:
                        del self.custom_responses["user_specific"][user][trigger]
            
            self.save_custom_responses()
            return True
        except Exception as e:
            print(f"خطأ في حذف الرد: {e}")
            return False
    
    def get_response(self, message: str, username: str = None) -> Optional[str]:
        """البحث عن رد مناسب للرسالة"""
        try:
            message_lower = message.lower().strip()
            
            # البحث في الردود الخاصة بالمستخدم أولاً
            if username and username in self.custom_responses["user_specific"]:
                for trigger, responses in self.custom_responses["user_specific"][username].items():
                    if trigger and trigger in message_lower and responses:
                        import random
                        return random.choice(responses)
            
            # البحث في الردود العامة - تحسين منطق البحث
            for trigger, responses in self.custom_responses["triggers"].items():
                if trigger and trigger.strip() and trigger in message_lower and responses:
                    import random
                    return random.choice(responses)
            
            return None
        except Exception as e:
            print(f"خطأ في البحث عن رد: {e}")
            return None
    
    def list_triggers(self, category: str = None) -> List[str]:
        """عرض قائمة بالتريجرز المتاحة"""
        try:
            if category and category in self.custom_responses["categories"]:
                return list(self.custom_responses["categories"][category].keys())
            else:
                return list(self.custom_responses["triggers"].keys())
        except Exception as e:
            print(f"خطأ في عرض التريجرز: {e}")
            return []
    
    def get_trigger_responses(self, trigger: str) -> List[str]:
        """عرض جميع ردود تريجر معين"""
        try:
            trigger = trigger.lower().strip()
            return self.custom_responses["triggers"].get(trigger, [])
        except Exception as e:
            print(f"خطأ في عرض ردود التريجر: {e}")
            return []
    
    def get_categories(self) -> List[str]:
        """عرض قائمة الفئات المتاحة"""
        return list(self.custom_responses["categories"].keys())
    
    def get_stats(self) -> Dict:
        """إحصائيات الردود المخصصة"""
        try:
            total_triggers = len(self.custom_responses["triggers"])
            total_responses = sum(len(responses) for responses in self.custom_responses["triggers"].values())
            
            category_stats = {}
            for category, triggers in self.custom_responses["categories"].items():
                category_stats[category] = len(triggers)
            
            user_specific_count = len(self.custom_responses["user_specific"])
            
            return {
                "total_triggers": total_triggers,
                "total_responses": total_responses,
                "categories": category_stats,
                "user_specific_users": user_specific_count
            }
        except Exception as e:
            print(f"خطأ في حساب الإحصائيات: {e}")
            return {}
    
    def export_responses(self, filename: str = None) -> bool:
        """تصدير الردود إلى ملف"""
        try:
            if not filename:
                filename = f"responses_backup_{random.randint(1000, 9999)}.json"
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.custom_responses, f, ensure_ascii=False, indent=2)
            
            print(f"✅ تم تصدير الردود إلى {filename}")
            return True
        except Exception as e:
            print(f"خطأ في تصدير الردود: {e}")
            return False
    
    def import_responses(self, filename: str) -> bool:
        """استيراد الردود من ملف"""
        try:
            if not os.path.exists(filename):
                print(f"❌ الملف {filename} غير موجود")
                return False
            
            with open(filename, 'r', encoding='utf-8') as f:
                imported_responses = json.load(f)
            
            # دمج الردود المستوردة مع الموجودة
            for trigger, responses in imported_responses.get("triggers", {}).items():
                if trigger not in self.custom_responses["triggers"]:
                    self.custom_responses["triggers"][trigger] = []
                
                for response in responses:
                    if response not in self.custom_responses["triggers"][trigger]:
                        self.custom_responses["triggers"][trigger].append(response)
            
            self.save_custom_responses()
            print(f"✅ تم استيراد الردود من {filename}")
            return True
        except Exception as e:
            print(f"خطأ في استيراد الردود: {e}")
            return False

# إنشاء مثيل عالمي
response_manager = ResponseManager()
