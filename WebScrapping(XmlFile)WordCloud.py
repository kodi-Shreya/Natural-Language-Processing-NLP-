# XML scrapping for xml sheet 

import os
os.chdir(r"C:\Users\Sonu\Downloads\14. NLP WEB SCRAPING\xml_single articles")

import xml.etree.ElementTree as ET

tree = ET.parse("769952.xml")
root = tree.getroot()

root = ET.tostring(root, encoding='utf8').decode('utf8')

root

import re, string, unicodedata
import nltk

from bs4 import BeautifulSoup
from nltk import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import  LancasterStemmer, WordNetLemmatizer

def strip_html(text):
    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text()

def remove_between_square_brackets(text):
    return re.sub(r'\[[^]]*\]', '', text)


def denoise_text(text):
    text = strip_html(text)
    text = remove_between_square_brackets(text)
    text = re.sub(' ', "", text)
    return text

sample = denoise_text(root)
print(sample)

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from nltk.corpus import stopwords
stopwords.words('english') 

len(stopwords.words('english'))

from nltk.tokenize import word_tokenize
sample
sample_tokens = word_tokenize(sample)

from nltk.tokenize import sent_tokenize

NE_sample = sample
NE_tokens = word_tokenize(NE_sample)
NE_tokens

from nltk import pos_tag, ne_chunk

NE_tags = nltk.pos_tag(NE_tokens)
NE_tags

from wordcloud import WordCloud
import matplotlib.pyplot as plt

wordcloud = WordCloud(width=420,height=200,margin=2,background_color='black',colormap='Accent',mode='RGBA').generate(sample)
plt.imshow(wordcloud, interpolation='quadric')
plt.axis("off")
plt.margins(x=0,y=0)
plt.show()
