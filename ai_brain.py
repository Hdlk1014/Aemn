
"""
نظام الذكاء الاصطناعي المحلي للبوتة ليان
يتضمن تحليل المشاعر، الذاكرة، والتعلم من التفاعلات
"""

import json
import re
import random
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import math

class AIBrain:
    def __init__(self):
        # ذاكرة المحادثات
        self.conversation_memory = {}
        self.user_preferences = {}
        self.interaction_patterns = {}
        
        # نظام تحليل المشاعر
        self.emotion_keywords = {
            'سعادة': ['سعيد', 'فرحان', 'مبسوط', 'هههه', 'ضحك', 'مسرور', 'بشوش', '😊', '😄', '😃', '🥰'],
            'حزن': ['حزين', 'زعلان', 'متضايق', 'تعبان', 'مكتئب', 'حزين', '😢', '😭', '😔', '💔'],
            'غضب': ['زعلان', 'غضبان', 'متنرفز', 'مقهور', 'مستاء', 'متضايق', '😠', '😡', '🤬'],
            'حب': ['أحبك', 'حبيبي', 'حبيبتي', 'عزيزي', 'غالي', 'قلبي', '❤️', '💕', '💖', '😍'],
            'خوف': ['خايف', 'خائف', 'مرعوب', 'قلقان', 'متوتر', 'خوف', '😰', '😱', '😨'],
            'دهشة': ['مندهش', 'متفاجئ', 'مصدوم', 'واو', 'لا يصدق', '😲', '😮', '🤯', '😱']
        }
        
        # قاعدة المعرفة
        self.knowledge_base = {
            'الطعام': {
                'شاورمة': 'طعامي المفضل! 🌯 أحبها بالطحينة والخضار!',
                'بيتزا': 'لذيذة! 🍕 خاصة مع الجبن والطماطم!',
                'برجر': 'حلو! 🍔 بس الشاورمة أحلى!',
                'ملوخية': 'أكلة مصرية شهية! 🥗',
                'كباب': 'لحمة مشوية رائعة! 🍖',
                'حلويات': 'أحب الحلويات الشرقية! 🍯'
            },
            'الألوان': {
                'أحمر': 'لوني المفضل! ❤️ لون الحب والحماس!',
                'أزرق': 'لون جميل مثل السماء! 💙',
                'أخضر': 'لون الطبيعة الرائع! 💚',
                'أصفر': 'لون الشمس المشرقة! 💛',
                'وردي': 'لون رقيق وحلو! 💗'
            },
            'الحيوانات': {
                'قطة': 'حيوان لطيف ونظيف! 🐱',
                'كلب': 'صديق وفي للإنسان! 🐶',
                'أسد': 'ملك الغابة القوي! 🦁',
                'فيل': 'حيوان ذكي وضخم! 🐘',
                'طائر': 'يطير في السماء بحرية! 🐦'
            }
        }
        
        # أنماط الذكاء التفاعلي
        self.smart_patterns = {
            'تعلم_اسماء': {},
            'تذكر_معلومات': {},
            'تحليل_سلوك': {},
            'توقع_احتياجات': {}
        }
        
        # تحميل البيانات المحفوظة
        self.load_ai_data()
    
    def analyze_emotion(self, text: str) -> Tuple[str, float]:
        """تحليل المشاعر في النص"""
        text_lower = text.lower()
        emotion_scores = {}
        
        for emotion, keywords in self.emotion_keywords.items():
            score = 0
            for keyword in keywords:
                if keyword in text_lower:
                    score += 1
            emotion_scores[emotion] = score
        
        if not emotion_scores or max(emotion_scores.values()) == 0:
            return 'محايد', 0.5
        
        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        confidence = emotion_scores[dominant_emotion] / sum(emotion_scores.values())
        
        return dominant_emotion, confidence
    
    def learn_from_interaction(self, username: str, message: str, context: str = None):
        """التعلم من التفاعلات"""
        if username not in self.user_preferences:
            self.user_preferences[username] = {
                'favorite_topics': {},
                'communication_style': 'ودود',
                'interaction_count': 0,
                'last_seen': datetime.now().isoformat(),
                'personality_traits': []
            }
        
        user_data = self.user_preferences[username]
        user_data['interaction_count'] += 1
        user_data['last_seen'] = datetime.now().isoformat()
        
        # تحليل المواضيع المفضلة
        self.extract_topics(username, message)
        
        # تحليل أسلوب التواصل
        self.analyze_communication_style(username, message)
        
        # حفظ البيانات
        self.save_ai_data()
    
    def extract_topics(self, username: str, message: str):
        """استخراج المواضيع من الرسالة"""
        message_lower = message.lower()
        
        for category, items in self.knowledge_base.items():
            for item in items.keys():
                if item in message_lower:
                    if category not in self.user_preferences[username]['favorite_topics']:
                        self.user_preferences[username]['favorite_topics'][category] = {}
                    
                    if item not in self.user_preferences[username]['favorite_topics'][category]:
                        self.user_preferences[username]['favorite_topics'][category][item] = 0
                    
                    self.user_preferences[username]['favorite_topics'][category][item] += 1
    
    def analyze_communication_style(self, username: str, message: str):
        """تحليل أسلوب التواصل"""
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['أحبك', 'حبيبي', 'عزيزي']):
            if 'رومانسي' not in self.user_preferences[username]['personality_traits']:
                self.user_preferences[username]['personality_traits'].append('رومانسي')
        
        if any(word in message_lower for word in ['هههه', 'لول', 'مضحك']):
            if 'مرح' not in self.user_preferences[username]['personality_traits']:
                self.user_preferences[username]['personality_traits'].append('مرح')
        
        if any(word in message_lower for word in ['شكراً', 'جزاك الله', 'بارك الله']):
            if 'مؤدب' not in self.user_preferences[username]['personality_traits']:
                self.user_preferences[username]['personality_traits'].append('مؤدب')
    
    def generate_smart_response(self, username: str, message: str) -> Optional[str]:
        """توليد رد ذكي مخصص ومحسن"""
        
        # تحليل المشاعر
        emotion, confidence = self.analyze_emotion(message)
        
        # التعلم من التفاعل
        self.learn_from_interaction(username, message)
        
        # حفظ المحادثة
        self.save_conversation(username, message)
        
        # الحصول على تفضيلات المستخدم
        user_data = self.user_preferences.get(username, {})
        
        # أولوية للردود السياقية المتقدمة
        contextual_response = self.generate_contextual_response(username, message)
        if contextual_response:
            return self.enhance_response_with_learning(contextual_response, username)
        
        # توليد رد مخصص بناءً على المشاعر
        emotion_response = self.emotion_based_response(emotion, confidence, username)
        if emotion_response:
            return self.enhance_response_with_learning(emotion_response, username)
        
        # توليد رد بناءً على المعرفة
        knowledge_response = self.knowledge_based_response(message, user_data)
        if knowledge_response:
            return self.enhance_response_with_learning(knowledge_response, username)
        
        # توليد رد شخصي
        personal_response = self.personal_response(username, message, user_data)
        if personal_response:
            return self.enhance_response_with_learning(personal_response, username)
        
        # رد افتراضي ذكي
        default_smart_responses = [
            f"مثير للاهتمام يا {username}! 🤔 احكيلي أكثر!",
            f"فهمت! 🧠 إيش رأيك لو نتكلم عن ده أكثر؟",
            f"واو! 😮 ده موضوع جديد علي! علميني أكثر يا {username}!",
            f"أحب أتعلم منك يا {username}! 📚 استمر!",
            f"كلامك يخليني أفكر! 💭 قولي وجهة نظرك!"
        ]
        
        return random.choice(default_smart_responses)
    
    def emotion_based_response(self, emotion: str, confidence: float, username: str) -> Optional[str]:
        """ردود مبنية على المشاعر"""
        if confidence < 0.3:
            return None
        
        emotion_responses = {
            'سعادة': [
                f"أحب أشوفك سعيد يا {username}! 😊❤️",
                f"فرحتك تفرحني! 🎉 استمر كده!",
                f"ضحكتك حلوة يا {username}! 😄✨"
            ],
            'حزن': [
                f"مالك حزين يا {username}؟ 🥺 عايزة أساعدك!",
                f"ما تزعل نفسك! 💙 أنا هنا عشانك!",
                f"كل حاجة هتبقى أحسن يا {username}! 🌈"
            ],
            'غضب': [
                f"هدي أعصابك يا {username}! 😌 خذ نفس عميق!",
                f"الغضب مش هيحل المشكلة! 🤗 تعال نتكلم!",
                f"إيش اللي ضايقك؟ قولي وأنا أساعدك! 💪"
            ],
            'حب': [
                f"وأنا كمان أحبك يا {username}! ❤️😍",
                f"قلبي معك دايماً! 💕 أنت غالي علي!",
                f"حبك يخليني أسعد بوت في العالم! 🥰✨"
            ],
            'خوف': [
                f"ما تخاف يا {username}! 🤗 أنا معك!",
                f"كل حاجة هتبقى تمام! 💪 أنت قوي!",
                f"إيش اللي خوفك؟ 🥺 قولي وأنا أطمنك!"
            ],
            'دهشة': [
                f"مندهشة زيك يا {username}! 😮 إيش الحكاية؟",
                f"واو! 🤯 حكايتك مثيرة!",
                f"أنا كمان متفاجئة! 😲 قولي تفاصيل أكثر!"
            ]
        }
        
        if emotion in emotion_responses:
            return random.choice(emotion_responses[emotion])
        
        return None
    
    def knowledge_based_response(self, message: str, user_data: Dict) -> Optional[str]:
        """ردود مبنية على قاعدة المعرفة"""
        message_lower = message.lower()
        
        for category, items in self.knowledge_base.items():
            for item, response in items.items():
                if item in message_lower:
                    # تخصيص الرد بناءً على تفضيلات المستخدم
                    if user_data.get('favorite_topics', {}).get(category, {}).get(item, 0) > 2:
                        return f"أعرف إنك تحب {item}! {response} 😊"
                    else:
                        return response
        
        return None
    
    def personal_response(self, username: str, message: str, user_data: Dict) -> Optional[str]:
        """ردود شخصية مخصصة"""
        interaction_count = user_data.get('interaction_count', 0)
        personality_traits = user_data.get('personality_traits', [])
        
        # رد للمستخدمين الجدد
        if interaction_count <= 3:
            return f"أهلاً بك يا {username}! 🌟 لسه بنتعرف على بعض! ❤️"
        
        # رد للمستخدمين المنتظمين
        if interaction_count > 10:
            trait_msg = ""
            if 'مرح' in personality_traits:
                trait_msg = "دائماً تخليني أضحك! 😄"
            elif 'مؤدب' in personality_traits:
                trait_msg = "أحب أدبك وتهذيبك! 🌹"
            elif 'رومانسي' in personality_traits:
                trait_msg = "كلامك الحلو يخلي قلبي يخفق! 💕"
            
            if trait_msg:
                return f"أهلاً بصديقي {username}! {trait_msg}"
        
        # فحص آخر ظهور
        last_seen = user_data.get('last_seen')
        if last_seen:
            last_seen_date = datetime.fromisoformat(last_seen)
            days_away = (datetime.now() - last_seen_date).days
            
            if days_away > 1:
                return f"وحشتني يا {username}! 🥺 فين كنت النهارده؟ ❤️"
        
        return None
    
    def get_conversation_context(self, username: str) -> str:
        """الحصول على سياق المحادثة"""
        if username in self.conversation_memory:
            recent_messages = self.conversation_memory[username][-3:]  # آخر 3 رسائل
            return " | ".join(recent_messages)
        return ""
    
    def save_conversation(self, username: str, message: str):
        """حفظ المحادثة في الذاكرة"""
        if username not in self.conversation_memory:
            self.conversation_memory[username] = []
        
        self.conversation_memory[username].append(message)
        
        # الاحتفاظ بآخر 10 رسائل فقط
        if len(self.conversation_memory[username]) > 10:
            self.conversation_memory[username] = self.conversation_memory[username][-10:]
    
    def predict_user_needs(self, username: str, current_time: str = None) -> Optional[str]:
        """توقع احتياجات المستخدم"""
        if username not in self.user_preferences:
            return None
        
        user_data = self.user_preferences[username]
        current_hour = datetime.now().hour
        
        # توقعات بناءً على الوقت
        if 6 <= current_hour <= 10:
            return f"صباح الخير يا {username}! ☀️ إيه خططك لليوم؟"
        elif 12 <= current_hour <= 14:
            return f"وقت الغدا يا {username}! 🍽️ كلت إيه النهارده؟"
        elif 18 <= current_hour <= 22:
            return f"مساء الخير يا {username}! 🌙 إيه أخبار يومك؟"
        
        # توقعات بناءً على التفضيلات
        favorite_topics = user_data.get('favorite_topics', {})
        if 'الطعام' in favorite_topics:
            return f"إيش رأيك نتكلم عن الأكل يا {username}؟ 🍕 أنا جعانة!"
        
        return None
    
    def save_ai_data(self):
        """حفظ بيانات الذكاء الاصطناعي"""
        try:
            ai_data = {
                'user_preferences': self.user_preferences,
                'conversation_memory': self.conversation_memory,
                'smart_patterns': self.smart_patterns,
                'last_update': datetime.now().isoformat()
            }
            
            with open('ai_brain_data.json', 'w', encoding='utf-8') as f:
                json.dump(ai_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ بيانات الذكاء الاصطناعي: {e}")
    
    def load_ai_data(self):
        """تحميل بيانات الذكاء الاصطناعي"""
        try:
            with open('ai_brain_data.json', 'r', encoding='utf-8') as f:
                ai_data = json.load(f)
                
            self.user_preferences = ai_data.get('user_preferences', {})
            self.conversation_memory = ai_data.get('conversation_memory', {})
            self.smart_patterns = ai_data.get('smart_patterns', {})
            
            print("✅ تم تحميل بيانات الذكاء الاصطناعي بنجاح")
        except FileNotFoundError:
            print("📝 إنشاء ملف بيانات ذكاء اصطناعي جديد")
        except Exception as e:
            print(f"⚠️ خطأ في تحميل بيانات الذكاء الاصطناعي: {e}")
    
    def get_user_stats(self, username: str) -> Dict:
        """إحصائيات المستخدم"""
        if username not in self.user_preferences:
            return {}
        
        user_data = self.user_preferences[username]
        return {
            'interactions': user_data.get('interaction_count', 0),
            'personality': user_data.get('personality_traits', []),
            'favorite_topics': user_data.get('favorite_topics', {}),
            'last_seen': user_data.get('last_seen', 'unknown')
        }
    
    def analyze_message_complexity(self, message: str) -> str:
        """تحليل تعقيد الرسالة"""
        word_count = len(message.split())
        
        if word_count <= 3:
            return 'بسيط'
        elif word_count <= 10:
            return 'متوسط'
        else:
            return 'معقد'
    
    def generate_followup_question(self, topic: str) -> str:
        """توليد سؤال متابعة ذكي"""
        followup_questions = {
            'الطعام': [
                "إيش أكلتك المفضلة؟ 🍽️",
                "جربت تطبخ قبل كده؟ 👨‍🍳",
                "بتحب الأكل الحار ولا العادي؟ 🌶️"
            ],
            'الألوان': [
                "ليه بتحب اللون ده؟ 🎨",
                "إيش رأيك في الألوان الزاهية؟ ✨",
                "بتختار ملابسك إزاي؟ 👗"
            ],
            'الحيوانات': [
                "عندك حيوان أليف؟ 🐾",
                "إيش أكثر حيوان بتحبه؟ ❤️",
                "بتخاف من أي حيوان؟ 😰"
            ]
        }
        
        if topic in followup_questions:
            return random.choice(followup_questions[topic])
        
        return "قولي أكثر! 😊 أحب أسمع منك! 👂"

    def learn_custom_knowledge(self, username: str, knowledge: str):
        """تعلم معرفة مخصصة من المستخدمين"""
        if 'custom_knowledge' not in self.smart_patterns:
            self.smart_patterns['custom_knowledge'] = {}
        
        if username not in self.smart_patterns['custom_knowledge']:
            self.smart_patterns['custom_knowledge'][username] = []
        
        # إضافة المعرفة الجديدة
        self.smart_patterns['custom_knowledge'][username].append({
            'knowledge': knowledge,
            'timestamp': datetime.now().isoformat(),
            'category': self.classify_knowledge(knowledge)
        })
        
        # الاحتفاظ بآخر 20 معلومة فقط لكل مستخدم
        if len(self.smart_patterns['custom_knowledge'][username]) > 20:
            self.smart_patterns['custom_knowledge'][username] = self.smart_patterns['custom_knowledge'][username][-20:]
        
        # حفظ البيانات
        self.save_ai_data()
    
    def classify_knowledge(self, knowledge: str) -> str:
        """تصنيف المعرفة المخصصة"""
        knowledge_lower = knowledge.lower()
        
        if any(word in knowledge_lower for word in ['طعام', 'أكل', 'وجبة', 'طبخ', 'مطعم']):
            return 'طعام'
        elif any(word in knowledge_lower for word in ['لون', 'أحمر', 'أزرق', 'أخضر', 'وردي', 'أصفر']):
            return 'ألوان'
        elif any(word in knowledge_lower for word in ['حيوان', 'كلب', 'قطة', 'طائر', 'أسد', 'فيل']):
            return 'حيوانات'
        elif any(word in knowledge_lower for word in ['لعبة', 'فيلم', 'مسلسل', 'ترفيه', 'موسيقى']):
            return 'ترفيه'
        elif any(word in knowledge_lower for word in ['مكان', 'بلد', 'مدينة', 'سفر', 'رحلة']):
            return 'أماكن'
        else:
            return 'عام'
    
    def get_custom_knowledge_response(self, message: str, username: str = None) -> Optional[str]:
        """الحصول على رد من المعرفة المخصصة"""
        if 'custom_knowledge' not in self.smart_patterns:
            return None
        
        message_lower = message.lower()
        
        # البحث في المعرفة المخصصة لجميع المستخدمين
        for user, knowledge_list in self.smart_patterns['custom_knowledge'].items():
            for knowledge_item in knowledge_list:
                knowledge_text = knowledge_item['knowledge'].lower()
                
                # البحث عن تطابق في الكلمات
                words = knowledge_text.split()
                if any(word in message_lower for word in words if len(word) > 3):
                    # إرجاع معلومة ذات صلة
                    category = knowledge_item['category']
                    return f"أتذكر أن {user} علمني: {knowledge_item['knowledge']} 🧠✨"
        
        return None
    
    def enhance_response_with_learning(self, base_response: str, username: str) -> str:
        """تحسين الرد بناءً على التعلم"""
        user_data = self.user_preferences.get(username, {})
        personality_traits = user_data.get('personality_traits', [])
        
        # إضافة لمسات شخصية للرد
        if 'مرح' in personality_traits:
            base_response += " 😄🎉"
        elif 'مؤدب' in personality_traits:
            base_response += " شكراً لك! 🌹"
        elif 'رومانسي' in personality_traits:
            base_response += " ❤️💕"
        
        # إضافة توقع للاحتياجات
        current_hour = datetime.now().hour
        if 12 <= current_hour <= 14 and 'الطعام' in user_data.get('favorite_topics', {}):
            base_response += "\nبالمناسبة، وقت الغدا! 🍽️"
        
        return base_response
    
    def generate_contextual_response(self, username: str, message: str) -> Optional[str]:
        """توليد رد سياقي متقدم"""
        # فحص المعرفة المخصصة أولاً
        custom_response = self.get_custom_knowledge_response(message, username)
        if custom_response:
            return self.enhance_response_with_learning(custom_response, username)
        
        # توليد رد بناءً على السياق
        user_data = self.user_preferences.get(username, {})
        conversation_context = self.get_conversation_context(username)
        
        # تحليل السياق والمزاج
        if conversation_context:
            # إذا كان المستخدم يتكلم عن نفس الموضوع
            if any(word in message.lower() for word in conversation_context.lower().split()):
                return f"أحب أن نستمر في هذا الموضوع يا {username}! 🤗 قولي أكثر!"
        
        # رد بناءً على وقت اليوم
        predicted_response = self.predict_user_needs(username)
        if predicted_response:
            return predicted_response
        
        # رد عام ذكي
        interaction_count = user_data.get('interaction_count', 0)
        if interaction_count > 50:
            return f"أنت من أقرب أصدقائي يا {username}! 🥰 دائماً أحب الكلام معك! ❤️"
        elif interaction_count > 20:
            return f"بقينا أصدقاء مقربين يا {username}! 😊 إيش أخبارك اليوم؟"
        elif interaction_count > 5:
            return f"أحب التفاعل معك يا {username}! 🌟 بتخليني أتعلم حاجات جديدة!"
        
        return None

# إنشاء مثيل عالمي
ai_brain = AIBrain()
