import os
from moviepy.editor import VideoFileClip


def sentence_tokenization(text, base_video_path,k):
    paths = []
    size = len(text)
    for i in range(0, size):
        paths.append(" ")
    for i in range(0, size - 2):
        if text[i] != " " and text[i + 1] != " " and text[i + 2] != " ":
            st = ""
            st += text[i] + '-' + text[i + 1] + "-" + text[i + 2]
            video_path = f'{base_video_path}/{st}.mp4'
            if os.path.exists(video_path):
                first = i
                text[i] = ' '
                text[i + 1] = ' '
                text[i + 2] = ' '
                paths[first] = video_path
    return expression_tokenization(paths, text, base_video_path,k)


def expression_tokenization(paths, text, base_video_path,k):
    size = len(text)
    for i in range(0, size - 1):
        if text[i] != " " and text[i + 1] != " ":
            st = ""
            st += text[i] + "-" + text[i + 1]
            video_path = f'{base_video_path}/{st}.mp4'
            if os.path.exists(video_path):
                first = i
                text[i] = " "
                text[i + 1] = " "
                paths[first] = video_path
            # elif(k== "A" , os.path.exists(video_path)==0):
            #     directory = 'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/ArabicVideos'
            #     substring = text[i] + "-" + text[i+1]
            #     for filename in os.listdir(directory):
            #         if substring in filename:
            #             ans = input(f"Do you mean this : {filename} by typing this {text[i]} {text[i+1]}? Y or N\n")
            #             if (ans == "Y"):
            #                 first = i
            #                 text[i] = " "
            #                 text[i + 1] = " "
            #                 filepath = os.path.join(directory, filename)
            #                 paths[first] = filepath
            #                 break
            #             else:
            #                 break

    return word_tokenization(paths, text, base_video_path,k)


def word_tokenization(paths, text, base_video_path,k):
    size = len(text)
    for i in range(0, size):
        if text[i] != " ":
            video_path = f'{base_video_path}/{text[i]}.mp4'
            if os.path.exists(video_path):
                first_last = i
                text[i] = " "
                paths[first_last] = video_path
            # elif(k== "A" , os.path.exists(video_path)==0):
            #     directory = 'C:/Users/Marwan Hatem/Desktop/Graduation Project/DataBase/ArabicVideos'
            #     substring = text[i]
            #     for filename in os.listdir(directory):
            #         if substring in filename:
            #             ans = input(f"Do you mean this : {filename} by typing this {text[i]}? Y or N\n")
            #             if (ans == "Y"):
            #                 first_last = i
            #                 text[i] = " "
            #                 filepath = os.path.join(directory, filename)
            #                 paths[first_last] = filepath
            #                 break
            #             else:
            #                 break
    return alpha_tokenization(paths, text, base_video_path)


def alpha_tokenization(paths, text, base_video_path):
    size = len(text)
    counter = 0
    for i in range(0, size):
        if text[i] != " ":
            ind = i
            st = list(text[i])
            for j in st:
                video_path = f'{base_video_path}/{j}.mp4'
                paths.insert(ind + counter, video_path)
                counter = counter + 1
            text[i] = " "

    return paths


def standard(video_paths,k):
    if k == "A":
        fps = 30
        resol = (852, 480)
    elif k == "E":
        fps = 29.97002997002997
        resol = (640, 360)
    videos = []
    for path in video_paths:
        if path != " ":
            clip = VideoFileClip(path)
            clip = clip.resize(resol)
            clip = clip.set_fps(fps)
            videos.append(clip)
    return videos
