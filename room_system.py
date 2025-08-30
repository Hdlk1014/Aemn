
"""
نظام إدارة الغرف والنقل للبوتة ليان
يتيح إضافة غرف جديدة ونقل المستخدمين إليها
"""

import json
import os
from typing import Dict, Any, List, Optional
from datetime import datetime

class RoomSystem:
    def __init__(self):
        self.rooms_file = "bot_rooms.json"
        self.rooms_data = self.load_rooms_data()
        
    def load_rooms_data(self) -> Dict[str, Any]:
        """تحميل بيانات الغرف"""
        try:
            if os.path.exists(self.rooms_file):
                with open(self.rooms_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل بيانات الغرف: {e}")
            
        # البيانات الافتراضية
        default_data = {
            "rooms": {},  # قائمة الغرف
            "transfer_history": []  # تاريخ عمليات النقل
        }
        self.save_rooms_data(default_data)
        return default_data
    
    def save_rooms_data(self, data: Dict = None):
        """حفظ بيانات الغرف"""
        try:
            if data is None:
                data = self.rooms_data
                
            with open(self.rooms_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ بيانات الغرف: {e}")
    
    def add_room(self, room_name: str, room_id: str, room_link: str, added_by: str) -> Dict[str, Any]:
        """إضافة غرفة جديدة"""
        try:
            # التحقق من عدم وجود الغرفة مسبقاً
            if room_name in self.rooms_data["rooms"]:
                return {
                    "success": False,
                    "message": f"❌ الغرفة {room_name} موجودة بالفعل"
                }
            
            # التحقق من صحة معرف الغرفة
            if len(room_id) != 24:
                return {
                    "success": False,
                    "message": "❌ معرف الغرفة يجب أن يكون 24 حرف"
                }
            
            # إضافة الغرفة
            self.rooms_data["rooms"][room_name] = {
                "room_id": room_id,
                "room_link": room_link,
                "added_by": added_by,
                "added_at": datetime.now().isoformat(),
                "transfer_count": 0,
                "description": f"غرفة {room_name}"
            }
            
            self.save_rooms_data()
            
            return {
                "success": True,
                "message": f"✅ تم إضافة الغرفة {room_name} بنجاح",
                "room_name": room_name,
                "room_id": room_id,
                "total_rooms": len(self.rooms_data["rooms"])
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في إضافة الغرفة: {e}"
            }
    
    def remove_room(self, room_name: str, removed_by: str) -> Dict[str, Any]:
        """حذف غرفة"""
        try:
            # التحقق من وجود الغرفة
            if room_name not in self.rooms_data["rooms"]:
                return {
                    "success": False,
                    "message": f"❌ الغرفة {room_name} غير موجودة"
                }
            
            # حذف الغرفة
            room_data = self.rooms_data["rooms"].pop(room_name)
            
            # تسجيل العملية
            self.rooms_data["transfer_history"].append({
                "action": "room_removed",
                "room_name": room_name,
                "room_id": room_data["room_id"],
                "by": removed_by,
                "timestamp": datetime.now().isoformat()
            })
            
            self.save_rooms_data()
            
            return {
                "success": True,
                "message": f"✅ تم حذف الغرفة {room_name} بنجاح",
                "total_rooms": len(self.rooms_data["rooms"])
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في حذف الغرفة: {e}"
            }
    
    def get_room_info(self, room_name: str) -> Optional[Dict[str, Any]]:
        """الحصول على معلومات غرفة"""
        return self.rooms_data["rooms"].get(room_name)
    
    def get_all_rooms(self) -> Dict[str, Any]:
        """الحصول على جميع الغرف"""
        return self.rooms_data["rooms"]
    
    def get_room_id(self, room_name: str) -> Optional[str]:
        """الحصول على معرف الغرفة"""
        room_info = self.get_room_info(room_name)
        return room_info["room_id"] if room_info else None
    
    def get_room_link(self, room_name: str) -> Optional[str]:
        """الحصول على رابط الغرفة"""
        room_info = self.get_room_info(room_name)
        return room_info["room_link"] if room_info else None
    
    def log_transfer(self, user_transferred: str, target_room: str, transferred_by: str, transfer_type: str = "manual"):
        """تسجيل عملية نقل أو عرض"""
        try:
            # تحديث إحصائيات الغرفة (فقط للنقل الفعلي وليس العرض)
            if target_room in self.rooms_data["rooms"] and transfer_type != "view":
                self.rooms_data["rooms"][target_room]["transfer_count"] += 1
            
            # تسجيل العملية
            action = "room_viewed" if transfer_type == "view" else "user_transferred"
            self.rooms_data["transfer_history"].append({
                "action": action,
                "user": user_transferred,
                "target_room": target_room,
                "by": transferred_by,
                "type": transfer_type,
                "timestamp": datetime.now().isoformat()
            })
            
            self.save_rooms_data()
            
        except Exception as e:
            print(f"خطأ في تسجيل عملية النقل: {e}")
    
    def get_room_stats(self) -> Dict[str, Any]:
        """الحصول على إحصائيات الغرف"""
        total_rooms = len(self.rooms_data["rooms"])
        total_transfers = sum(room["transfer_count"] for room in self.rooms_data["rooms"].values())
        
        # أكثر الغرف استخداماً
        most_used_room = None
        if self.rooms_data["rooms"]:
            most_used_room = max(
                self.rooms_data["rooms"].items(), 
                key=lambda x: x[1]["transfer_count"]
            )
        
        return {
            "total_rooms": total_rooms,
            "total_transfers": total_transfers,
            "most_used_room": most_used_room[0] if most_used_room else None,
            "most_used_count": most_used_room[1]["transfer_count"] if most_used_room else 0
        }
    
    def search_rooms(self, query: str) -> List[str]:
        """البحث في الغرف"""
        query_lower = query.lower()
        matching_rooms = []
        
        for room_name in self.rooms_data["rooms"]:
            if query_lower in room_name.lower():
                matching_rooms.append(room_name)
        
        return matching_rooms
    
    def edit_room(self, room_name: str, new_name: str = None, new_link: str = None, 
                  new_description: str = None, edited_by: str = None) -> Dict[str, Any]:
        """تعديل بيانات غرفة"""
        try:
            if room_name not in self.rooms_data["rooms"]:
                return {
                    "success": False,
                    "message": f"❌ الغرفة {room_name} غير موجودة"
                }
            
            room_data = self.rooms_data["rooms"][room_name]
            changes = []
            
            # تعديل الاسم
            if new_name and new_name != room_name:
                if new_name in self.rooms_data["rooms"]:
                    return {
                        "success": False,
                        "message": f"❌ الاسم {new_name} مستخدم بالفعل"
                    }
                
                # نقل البيانات للاسم الجديد
                self.rooms_data["rooms"][new_name] = room_data
                del self.rooms_data["rooms"][room_name]
                room_name = new_name
                changes.append(f"الاسم → {new_name}")
            
            # تعديل الرابط
            if new_link:
                self.rooms_data["rooms"][room_name]["room_link"] = new_link
                changes.append("الرابط")
            
            # تعديل الوصف
            if new_description:
                self.rooms_data["rooms"][room_name]["description"] = new_description
                changes.append("الوصف")
            
            # تسجيل التعديل
            if changes and edited_by:
                self.rooms_data["transfer_history"].append({
                    "action": "room_edited",
                    "room_name": room_name,
                    "changes": changes,
                    "by": edited_by,
                    "timestamp": datetime.now().isoformat()
                })
            
            self.save_rooms_data()
            
            return {
                "success": True,
                "message": f"✅ تم تعديل الغرفة {room_name}",
                "changes": changes
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ خطأ في تعديل الغرفة: {e}"
            }

# إنشاء مثيل عالمي
room_system = RoomSystem()
