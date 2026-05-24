import NLP_Arabic,NLP_English
language=input("Enter the language you want to translate from (A) for Arabic (E) for English : \n")
if(language=="E"):
    tx=NLP_English.take_input()
    NLP_English.sentence_tokenization(tx)
    V=NLP_English.standard(NLP_English.final_paths)
    NLP_English.video(V)

elif(language=="A"):
    tx = NLP_Arabic.take_input()
    #print(tx)
    #NLP_Arabic.word_tokenization(tx)
    NLP_Arabic.sentence_tokenization(tx)
    print(NLP_Arabic.final_paths)
    V = NLP_Arabic.standard(NLP_Arabic.final_paths)
    NLP_Arabic.video(V)