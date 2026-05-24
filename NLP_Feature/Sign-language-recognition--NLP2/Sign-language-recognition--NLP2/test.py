from moviepy.video.compositing.concatenate import concatenate_videoclips
import os
import text_sign.english as english
import text_sign.arabic as arabic
import text_sign.utils as utils
import speech_recognition as sr


def video(videos):
    final_clip = concatenate_videoclips(videos)
    final_clip.write_videofile(f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/Testing_unit/Test.mp4')
    os.startfile(f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/Testing_unit/Test.mp4')


def take_input(lang="en"):
    choice = int(input("Enter whether you want to use the MIC(1),Text(2): "))
    if (choice == 1):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say something!")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source)
        try:
            text = r.recognize_google(audio, language='en-US' if lang == "en" else "ar-AR")
            print("You said: {}".format(text))
        except sr.UnknownValueError:
            print("Sorry, I didn't understand what you said.")
        except sr.RequestError:
            print("Sorry, my speech service is down.")
    elif choice == 2:
        text = input("Enter the text you want to translate: ")
        if(text==" "):
            while(text==" "):
                print("You didn't enter anything\n")
                text = input("Enter the text you want to translate: ")
    return text


if __name__ == "__main__":
    language = input("Enter the language you want to translate from (A) for Arabic (E) for English : \n")
    if language == "E":
        text = take_input("en")
        cleaned = english.clean(text)
        cleaned=english.lemma(cleaned)
        paths = utils.sentence_tokenization(cleaned, "C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/ScrabedVideos",language)
        clips = utils.standard(paths,language)
        video(clips)

    if language == "A":
        text = take_input("ar")
        cleaned = arabic.clean(text)
        paths = utils.sentence_tokenization(cleaned, "C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/ArabicVideos",language)
        clips = utils.standard(paths,language)
        video(clips)
