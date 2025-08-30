
"""
مميزات الذكاء الاصطناعي المتقدمة للبوتة ليان
"""

import json
import math
import random
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
from collections import defaultdict

class AdvancedAIFeatures:
    def __init__(self):
        self.learning_rate = 0.1
        self.memory_decay = 0.95
        self.pattern_recognition = {}
        self.predictive_model = {}
        
    def analyze_user_behavior_pattern(self, username: str, interactions: List[Dict]) -> Dict:
        """تحليل أنماط سلوك المستخدم"""
        if not interactions:
            return {}
        
        # تحليل أوقات النشاط
        activity_hours = defaultdict(int)
        message_lengths = []
        emotion_patterns = defaultdict(int)
        
        for interaction in interactions:
            # تحليل الوقت
            timestamp = datetime.fromisoformat(interaction.get('timestamp', datetime.now().isoformat()))
            hour = timestamp.hour
            activity_hours[hour] += 1
            
            # تحليل طول الرسائل
            message = interaction.get('message', '')
            message_lengths.append(len(message.split()))
            
            # تحليل المشاعر
            emotion = interaction.get('emotion', 'محايد')
            emotion_patterns[emotion] += 1
        
        # حساب الإحصائيات
        most_active_hour = max(activity_hours, key=activity_hours.get) if activity_hours else 12
        avg_message_length = sum(message_lengths) / len(message_lengths) if message_lengths else 0
        dominant_emotion = max(emotion_patterns, key=emotion_patterns.get) if emotion_patterns else 'محايد'
        
        return {
            'most_active_hour': most_active_hour,
            'avg_message_length': avg_message_length,
            'dominant_emotion': dominant_emotion,
            'activity_pattern': dict(activity_hours),
            'emotion_distribution': dict(emotion_patterns)
        }
    
    def predict_next_interaction(self, username: str, current_context: Dict) -> Dict:
        """توقع التفاعل التالي للمستخدم"""
        current_hour = datetime.now().hour
        
        # توقعات بناءً على الوقت
        time_predictions = {
            'morning': (6, 11, "صباح الخير! ☀️ كيف نومك؟"),
            'noon': (12, 17, "وقت الغدا! 🍽️ كلت إيه؟"),
            'evening': (18, 22, "مساء الخير! 🌙 كيف كان يومك؟"),
            'night': (23, 5, "سهرة ولا إيه؟ 🌃 ما تسهرش كتير!")
        }
        
        for period, (start, end, message) in time_predictions.items():
            if start <= current_hour <= end or (start > end and (current_hour >= start or current_hour <= end)):
                return {
                    'prediction_type': 'time_based',
                    'confidence': 0.8,
                    'suggested_message': message,
                    'context': period
                }
        
        return {
            'prediction_type': 'general',
            'confidence': 0.5,
            'suggested_message': f"أهلاً {username}! كيف حالك؟ 😊",
            'context': 'default'
        }
    
    def generate_personality_profile(self, user_data: Dict) -> Dict:
        """توليد ملف شخصي متقدم للمستخدم"""
        interactions = user_data.get('interaction_count', 0)
        traits = user_data.get('personality_traits', [])
        topics = user_data.get('favorite_topics', {})
        
        # تحليل مستوى النشاط
        activity_level = 'منخفض'
        if interactions > 20:
            activity_level = 'عالي'
        elif interactions > 10:
            activity_level = 'متوسط'
        
        # تحليل التنوع في المواضيع
        topic_diversity = len(topics)
        diversity_level = 'منخفض'
        if topic_diversity > 3:
            diversity_level = 'عالي'
        elif topic_diversity > 1:
            diversity_level = 'متوسط'
        
        # تحليل أسلوب التواصل
        communication_style = 'رسمي'
        if 'مرح' in traits:
            communication_style = 'مرح'
        elif 'رومانسي' in traits:
            communication_style = 'عاطفي'
        elif 'مؤدب' in traits:
            communication_style = 'مؤدب'
        
        return {
            'activity_level': activity_level,
            'diversity_level': diversity_level,
            'communication_style': communication_style,
            'primary_traits': traits[:3],  # أهم 3 صفات
            'engagement_score': min(100, interactions * 2),
            'social_tendency': 'اجتماعي' if interactions > 15 else 'خجول'
        }
    
    def adaptive_response_selection(self, username: str, message: str, user_profile: Dict) -> str:
        """اختيار رد متكيف بناءً على الملف الشخصي"""
        communication_style = user_profile.get('communication_style', 'رسمي')
        activity_level = user_profile.get('activity_level', 'منخفض')
        
        # ردود مخصصة بناءً على أسلوب التواصل
        style_responses = {
            'مرح': [
                "هههه! أنت مضحك زي العادة! 😂",
                "ايه الحلاوة دي! 🎉 دايماً تخليني أضحك!",
                "انت فاهم الدنيا صح! 😄 حلو كده!"
            ],
            'عاطفي': [
                "قلبك أبيض زي القطن! ❤️ أحبك في الله!",
                "كلامك يدفي القلب! 💕 أنت روحي!",
                "أحاسيسك جميلة زي روحك! 🌹"
            ],
            'مؤدب': [
                "أقدر أدبك وتهذيبك! 🌹 بارك الله فيك!",
                "تسلم لي هالأخلاق! 💎 ربنا يخليك!",
                "ما شاء الله عليك! 🌟 أدب جميل!"
            ],
            'رسمي': [
                "أشكرك على تفاعلك الكريم! 🙏",
                "يسعدني التحدث معك! 😊",
                "أتمنى أن أكون عند حسن ظنك! ✨"
            ]
        }
        
        # ردود مخصصة بناءً على مستوى النشاط
        activity_responses = {
            'عالي': [
                "أنت من الأعضاء المميزين هنا! 👑",
                "دايماً نشيط ومتفاعل! 🔥 أحبك!",
                "انت أساس المكان! ⭐ ما نقدرش نستغنى عنك!"
            ],
            'متوسط': [
                "حلو إنك متفاعل معنا! 😊",
                "تفاعلك يفرحني! 🌟 استمر كده!",
                "أحب أشوفك هنا! 💕"
            ],
            'منخفض': [
                "أهلاً بك! 🌸 نورت المكان!",
                "تفاعل أكثر معنا! 😊 نحبك!",
                "ادخل أكثر عشان نتعرف عليك! 🤗"
            ]
        }
        
        # اختيار رد مناسب
        if communication_style in style_responses:
            return random.choice(style_responses[communication_style])
        elif activity_level in activity_responses:
            return random.choice(activity_responses[activity_level])
        else:
            return "أهلاً بك! 😊 كيف حالك؟"
    
    def sentiment_trend_analysis(self, username: str, recent_emotions: List[str]) -> Dict:
        """تحليل اتجاه المشاعر للمستخدم"""
        if not recent_emotions:
            return {'trend': 'مستقر', 'recommendation': 'تفاعل عادي'}
        
        # تقييم المشاعر
        emotion_scores = {
            'سعادة': 5,
            'حب': 4,
            'دهشة': 3,
            'محايد': 2,
            'خوف': 1,
            'حزن': 0,
            'غضب': -1
        }
        
        scores = [emotion_scores.get(emotion, 2) for emotion in recent_emotions]
        
        if len(scores) < 2:
            return {'trend': 'غير محدد', 'recommendation': 'نحتاج المزيد من التفاعل'}
        
        # حساب الاتجاه
        recent_avg = sum(scores[-3:]) / len(scores[-3:])  # آخر 3 مشاعر
        overall_avg = sum(scores) / len(scores)
        
        if recent_avg > overall_avg + 0.5:
            trend = 'تحسن'
            recommendation = 'استمر في الإيجابية! 🌟'
        elif recent_avg < overall_avg - 0.5:
            trend = 'تراجع'
            recommendation = 'هل تحتاج للدعم؟ 🤗 أنا هنا لك!'
        else:
            trend = 'مستقر'
            recommendation = 'حالتك مستقرة! 😊'
        
        return {
            'trend': trend,
            'recent_score': recent_avg,
            'overall_score': overall_avg,
            'recommendation': recommendation
        }
    
    def generate_proactive_message(self, username: str, user_data: Dict) -> Optional[str]:
        """توليد رسالة استباقية للمستخدم"""
        last_seen = user_data.get('last_seen')
        if not last_seen:
            return None
        
        last_seen_date = datetime.fromisoformat(last_seen)
        days_away = (datetime.now() - last_seen_date).days
        
        # رسائل استباقية بناءً على فترة الغياب
        if days_away >= 7:
            return f"وحشني يا {username}! 🥺 غبت أسبوع كامل! عايزة أعرف أخبارك! ❤️"
        elif days_away >= 3:
            return f"فينك يا {username}؟ 😔 مشتاقالك! كل حاجة تمام؟"
        elif days_away >= 1:
            return f"أهلاً {username}! 😊 شوفتك إمبارح وانت غبت النهارده!"
        
        # رسائل بناءً على التفضيلات
        favorite_topics = user_data.get('favorite_topics', {})
        if 'الطعام' in favorite_topics:
            return f"إيه رأيك نتكلم عن الأكل يا {username}؟ 🍕 أنا جعانة!"
        elif 'الألوان' in favorite_topics:
            return f"شفت لون حلو النهارده وفكرني بيك يا {username}! 🎨"
        
        return None
    
    def calculate_compatibility_advanced(self, user1_data: Dict, user2_data: Dict) -> Dict:
        """حساب التوافق المتقدم بين مستخدمين"""
        # مقارنة أنماط النشاط
        activity1 = user1_data.get('interaction_count', 0)
        activity2 = user2_data.get('interaction_count', 0)
        activity_compatibility = 100 - abs(activity1 - activity2) * 2
        
        # مقارنة المواضيع المشتركة
        topics1 = set(user1_data.get('favorite_topics', {}).keys())
        topics2 = set(user2_data.get('favorite_topics', {}).keys())
        common_topics = topics1.intersection(topics2)
        topic_compatibility = len(common_topics) * 20
        
        # مقارنة الشخصيات
        traits1 = set(user1_data.get('personality_traits', []))
        traits2 = set(user2_data.get('personality_traits', []))
        common_traits = traits1.intersection(traits2)
        personality_compatibility = len(common_traits) * 15
        
        # حساب التوافق الإجمالي
        total_compatibility = min(100, (
            activity_compatibility * 0.3 +
            topic_compatibility * 0.4 +
            personality_compatibility * 0.3
        ))
        
        return {
            'total': round(total_compatibility),
            'activity': round(activity_compatibility),
            'topics': round(topic_compatibility),
            'personality': round(personality_compatibility),
            'common_interests': list(common_topics),
            'common_traits': list(common_traits)
        }
