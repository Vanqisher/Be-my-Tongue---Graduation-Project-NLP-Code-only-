import speech_recognition as sr
from moviepy.editor import VideoFileClip, concatenate_videoclips
from nltk.stem import WordNetLemmatizer
import os
import re
final_paths = []
def take_input():
    choice = int(input("Enter whether you want to use the MIC(1),Text(2): "))
    if (choice == 1):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say something!")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source)
        try:
            text = r.recognize_google(audio,language='en-US')
            print("You said: {}".format(text))
        except sr.UnknownValueError:
            print("Sorry, I didn't understand what you said.")
        except sr.RequestError:
            print("Sorry, my speech service is down.")
    elif (choice == 2):
        text = input("Enter the text you want to translate: ")
    text = clean(text)
    return text


def clean(text):
    final = ""
    counter = 0
    flag = False
    text = text.strip().lower().replace(",", " ").replace(".", " ").replace("\"", " ")
    text = re.findall("[a-zA-Z0-9 ]", text)
    size = len(text)
    for i in text:
        if (counter != size):
            if (i == " " and flag == False):
                a = True
                final += "-"
            elif (i == " " and flag == True):
                continue

            else:
                flag = False
                final += i
        counter = counter + 1
    final = final.split("-")
    return final


def lemma(text):
    lemmatizer = WordNetLemmatizer()
    size = len(text)
    for i in range(0, size):
        lemmatized_verb = lemmatizer.lemmatize(text[i], pos='v')
        text[i] = lemmatized_verb

    return text


def sentence_tokenization(text):
    size = len(text)
    for i in range(0, size):
        final_paths.append(" ")
    for i in range(0, size - 2):
        if (text[i] != " " and text[i + 1] != " " and text[i + 2] != " "):
            st = ""
            st += text[i] + '-' + text[i + 1] + "-" + text[i + 2]
            video_path = f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/ScrabedVideos/{st}.mp4'
            if os.path.exists(video_path):
                first = i
                text[i] = ' '
                text[i + 1] = ' '
                text[i + 2] = ' '
                final_paths[first] = video_path
    experision_tokenization(text)


def experision_tokenization(text):
    size = len(text)
    for i in range(0, size - 1):
        if (text[i] != " " and text[i + 1] != " "):
            st = ""
            st += text[i] + "-" + text[i + 1]
            video_path = f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/ScrabedVideos/{st}.mp4'
            if os.path.exists(video_path):
                first = i
                text[i] = " "
                text[i + 1] = " "
                final_paths[first] = video_path
    word_tokenization(text)


def word_tokenization(text):
    size = len(text)
    for i in range(0, size):
        if (text[i] != " "):
            video_path = f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/ScrabedVideos/{text[i]}.mp4'
            if os.path.exists(video_path):
                first_last = i
                text[i] = " "
                final_paths[first_last] = video_path
    alpha_tokenization(text)


def alpha_tokenization(text):
    size = len(text)
    counter = 0
    for i in range(0, size):
        if (text[i] != " "):
            ind = i
            st = list(text[i])
            for j in st:
                video_path = f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/ScrabedVideos/alpha_numbers/{j}.mp4'
                final_paths.insert(ind + counter, video_path)
                counter = counter + 1
            text[i] = " "


def video(video_path):
    # Check if the video file exists
    video_clips = [VideoFileClip(filepath) for filepath in video_path]
    final_clip = concatenate_videoclips(video_clips)
    final_clip.write_videofile(f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/Testing_unit/Test.mp4')
    os.startfile(f'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/Testing_unit/Test.mp4')


def standard(videos):
    fps = 29.97002997002997
    resol = (640, 360)
    counter = 0
    V = []
    for i in videos:
        if(i!=" "):
            clip = VideoFileClip(i)
            clip = clip.resize(resol)
            clip = clip.set_fps(fps)
            clip.write_videofile("C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/edited_videos" + f'/{counter}.mp4')
            V.append("C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/EnglishVideos/edited_videos" + f'/{counter}.mp4')
            counter = counter + 1
    return V