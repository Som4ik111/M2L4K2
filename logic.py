# Задание №3
from translate import Translator
import requests
from collections import defaultdict

# Задание №5
questions = {
    'как тебя зовут': "Я супер-крутой-бот и мое предназначение помогать тебе!",
    'сколько тебе лет': "Это слишком философский вопрос"
}

class TextAnalysis():   
    
    # Задание №1
    memory = defaultdict(list)
    
    def __init__(self, text, owner):
        # Задание №2
        TextAnalysis.memory[owner].append(self)
        self.text = text
        self.translation_en = self.__translate(self.text, "ru", "en")
        self.translation_fr = self.__translate(self.text, "ru", "fr")
        self.translation_de = self.__translate(self.text, "ru", "de")
        
        # Задание №6
        if self.text.lower() in questions.keys():
            self.response = questions[self.text.lower()]
        else:
            self.response = self.get_answer()

    def __translate(self, text, from_lang, to_lang):
        try:
            # Задание №4
            translator = Translator(from_lang=from_lang, to_lang=to_lang)
            translate = translator.translate(text)
            return translate
        except:
            return "Перевод не удался"
    
    def get_answer(self):
        # Метод для получения ответа (будет реализован позже)
        return "Я пока не знаю, что ответить на это сообщение"