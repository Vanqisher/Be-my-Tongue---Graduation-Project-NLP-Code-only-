import re
from nltk.stem.isri import ISRIStemmer
from pyarabic.araby import strip_tashkeel
import pyarabic.araby as araby
import naftawayh.wordtag


def clean(text):
    final = ""
    counter = 0
    text = text.replace("أ", "ا").replace("آ", "ا").replace("إ", "ا").replace("ى", "ي")
    text = text.replace("،", " ").replace(".", " ").replace("؛", " ").replace(":", " ")
    text = text.replace("لأ", "لا").replace("ئ", "ي").replace("ء", "ا").replace("ؤ", "و")
    text = strip_tashkeel(text)
    text = re.findall("[ ء-ي0-9]", text)
    flag = False
    size = len(text)
    for i in text:
        if counter != size:
            if i == " " and flag is False:
                flag = True
                final += "-"
            elif i == " " and flag is True:
                continue
            else:
                flag = False
                final += i
        counter = counter + 1
    final = final.split("-")
    counter = 0
    for i in final:
        if i.startswith(araby.ALEF + araby.LAM) and i != "العب" and i != "الله":
            final[counter] = i[2:]
        counter = counter + 1
    tagger = naftawayh.wordtag.WordTagger()
    list_tags = tagger.word_tagging(final)
    stemmer = ISRIStemmer()
    counter = 0
    for word, tag in zip(final, list_tags):
        if tag == "v":
            root = stemmer.stem(word)
            final[counter] = root
        counter = counter + 1
    return final
