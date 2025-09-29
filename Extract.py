import re
from urlextract import URLExtract
import matplotlib.pyplot as plt
extract=URLExtract()
def fetch(user,df):
    if user!='Overall':
         df=df[df['user']==user]
        #fetch number of messages
    num_messages=df.shape[0]
        #fetch number of words
    words=[]
    for message in df['message']:
            words.extend(message.split())
    #fetch number of media messages
    media_patterns = [
        r"<Media omitted>",                # default WhatsApp omitted
        r"\.jpg|\.jpeg|\.png|\.gif",       # images
        r"\.mp4|\.mkv|\.mov|\.avi",        # videos
        r"\.mp3|\.aac|\.wav|\.opus",       # audio
        r"\.pdf|\.docx?|\.xlsx?|\.pptx?",  # docs
        r"\(file attached\)"               # WhatsApp export tag
    ]

    media_regex = re.compile("|".join(media_patterns), re.IGNORECASE)
    num_media = df['message'].apply(lambda x: bool(media_regex.search(str(x)))).sum()
    links=[]
    for message in df['message']:
          links.extend(extract.find_urls(message))
    return num_messages,len(words),num_media,len(links)
    


def fetch_most_freq(df):
      x=df['user'].value_counts().head()
      df=round((df['user'].value_counts()/df.shape[0])*100,2).reset_index().rename(columns={'index':'name','user':'percent'})
      return x,df