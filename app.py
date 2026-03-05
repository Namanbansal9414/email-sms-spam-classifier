import pickle
import string
import nltk
import streamlit as st
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')

ps = PorterStemmer()


def remove_punc(txt):
    return txt.translate(str.maketrans('','',string.punctuation))


def transform_text(text):
    text = text.lower()
    text = text.split()

    y = []
    for i in text:
        if i not in stopwords.words("english"):
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i.isalnum():
            y.append(i)
    
    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))


    return " ".join(y)



tfidf = pickle.load(open('vectorizer.pkl','rb'))
model = pickle.load(open('model.pkl', 'rb'))

st.title("Email/SMS Spam Classifier")

input_sms = st.text_area("Enter the message")

if st.button('predict'):

    punc_rem_sms = remove_punc(input_sms)
    transformed_sms = transform_text(punc_rem_sms)



    vector_input = tfidf.transform([transformed_sms])


    result = model.predict(vector_input)[0]


    if result == 1:
        st.header("Spam")
    else:
        st.header("Not Spam")



