import tkinter as tk
import nltk
from textblob import TextBlob
from newspaper import  Article

nltk.download('punkt')

url='https://edition.cnn.com/2020/09/13/tech/microsoft-tiktok-bytedance/index.html'
article= Article(url)
article.download()
article.parse()

print(f'Title: {article.title}')
print(f'Authors: {article.authors}')
print(f'Publication Date:{article.publish_date}')
print(f'Summary: {article.summary}')

analysis= TextBlob(article.text)
print(analysis.polarity)
print(f'Sentiment:{"positive" if analysis.polarity >0 else "negative" if analysis.polarity<0 else "neural"}')


root =tk.Tk()
root.title("News summarizer")
root.geometry('1200x600')

root.mainloop()
