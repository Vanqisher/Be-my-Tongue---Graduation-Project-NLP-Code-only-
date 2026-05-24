import re
from nltk import WordNetLemmatizer
def clean(text):
    final = ""
    counter = 0
    flag = False
    text = text.strip().lower().replace(",", " ").replace(".", " ").replace("\"", " ")
    text = re.findall("[a-zA-Z0-9 ]", text)
    size = len(text)
    for i in text:
        if counter != size:
            if i == " " and flag == False:
                flag = True
                final += "-"
            elif i == " " and flag == True:
                continue
            else:
                flag = False
                final += i
        counter = counter + 1
    final = final.split("-")
    print(final)
    return final

def lemma(text):
    lemmatizer = WordNetLemmatizer()
    size = len(text)
    for i in range(0, size):
        lemmatized_verb = lemmatizer.lemmatize(text[i], pos='v')
        text[i] = lemmatized_verb
    return text
