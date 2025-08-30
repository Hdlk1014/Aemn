
"""
نظام التوافق بين الأشخاص بناءً على الإحداثيات
"""

import math
import random

def calculate_compatibility(pos1, pos2):
    """حساب نسبة التوافق بناءً على المسافة بين الإحداثيات"""
    try:
        # حساب المسافة الإقليدية بين النقطتين
        distance = math.sqrt(
            (pos1.x - pos2.x) ** 2 + 
            (pos1.y - pos2.y) ** 2 + 
            (pos1.z - pos2.z) ** 2
        )
        
        # تحويل المسافة إلى نسبة توافق (كلما قلت المسافة زاد التوافق)
        # استخدام معادلة لتحويل المسافة إلى نسبة من 1% إلى 100%
        max_distance = 50.0  # أقصى مسافة متوقعة في الغرفة
        compatibility = max(1, min(100, 100 - (distance / max_distance * 99)))
        
        # إضافة عامل عشوائي للتنويع
        random_factor = random.uniform(0.8, 1.2)
        compatibility *= random_factor
        
        # التأكد من أن النسبة بين 1 و 100
        compatibility = max(1, min(100, compatibility))
        
        return round(compatibility, 1)
    except Exception as e:
        print(f"خطأ في حساب التوافق: {e}")
        return random.randint(1, 100)

def get_compatibility_message(percentage):
    """الحصول على رسالة التوافق المناسبة للنسبة"""
    if percentage >= 90:
        messages = [
            "💕 توافق مثالي! أنتما مخلوقان لبعضكما! 💫",
            "🔥 توافق استثنائي! حب من أول نظرة! ✨",
            "💖 توافق رائع جداً! قدر محتوم! 🌟"
        ]
    elif percentage >= 80:
        messages = [
            "💝 توافق ممتاز! علاقة قوية ومستقرة! 🌹",
            "💐 توافق رائع! تفاهم عالي جداً! 💫",
            "🌺 توافق عالي! شراكة مثالية! ✨"
        ]
    elif percentage >= 70:
        messages = [
            "💗 توافق جيد جداً! علاقة واعدة! 🌸",
            "🌷 توافق مرتفع! احتمالية نجاح عالية! 💕",
            "💞 توافق لطيف! تناغم جميل! 🦋"
        ]
    elif percentage >= 60:
        messages = [
            "💙 توافق جيد! بداية موفقة! 🌼",
            "💜 توافق مقبول! يمكن تطويره! 🌱",
            "💚 توافق معتدل! فرصة جميلة! 🍀"
        ]
    elif percentage >= 40:
        messages = [
            "💛 توافق متوسط! يحتاج وقت وصبر! ⏰",
            "🧡 توافق عادي! ممكن مع المحاولة! 💪",
            "💔 توافق ضعيف! تحديات كثيرة! 😅"
        ]
    else:
        messages = [
            "💔 توافق ضعيف جداً! ربما كأصدقاء فقط! 😢",
            "💥 لا يوجد توافق! أضداد تماماً! 🙈",
            "🌪️ توافق صعب! كالنار والماء! 💧🔥"
        ]
    
    return random.choice(messages)

def get_compatibility_advice(percentage):
    """الحصول على نصائح بناءً على نسبة التوافق"""
    if percentage >= 80:
        advice = [
            "💡 احرصا على التواصل المستمر!",
            "💡 استمتعا بالأوقات المشتركة!",
            "💡 حافظا على هذا التوافق الرائع!"
        ]
    elif percentage >= 60:
        advice = [
            "💡 اعملا على تطوير التفاهم!",
            "💡 اقضيا وقتاً أكثر معاً!",
            "💡 تعلما المزيد عن بعضكما!"
        ]
    else:
        advice = [
            "💡 حاولا فهم اختلافاتكما!",
            "💡 ابدآ كأصدقاء أولاً!",
            "💡 الصبر والتفاهم مفتاح النجاح!"
        ]
    
    return random.choice(advice)

def generate_compatibility_report(user1_name, user2_name, percentage):
    """إنشاء تقرير توافق شامل"""
    message = get_compatibility_message(percentage)
    advice = get_compatibility_advice(percentage)
    
    # إضافة عناصر ممتعة للتقرير
    elements = []
    
    if percentage >= 90:
        elements = ["🔥 الكيمياء", "💫 الانسجام", "✨ التفاهم", "💖 المحبة"]
    elif percentage >= 70:
        elements = ["🌟 التفاهم", "💕 الود", "🌸 الاحترام", "🦋 التناغم"]
    elif percentage >= 50:
        elements = ["💙 الصداقة", "🌼 التعاون", "🍀 الأمل", "🌱 النمو"]
    else:
        elements = ["💪 التحدي", "⏰ الوقت", "🎯 الهدف", "🌈 الأمل"]
    
    return {
        'percentage': percentage,
        'message': message,
        'advice': advice,
        'elements': elements
    }
