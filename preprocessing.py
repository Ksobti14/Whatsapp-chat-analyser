import re
import pandas as pd

def preprocessor(data):
    # regex to extract timestamps
    reg_expr = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s?(?:AM|PM|am|pm)?\s-\s'

    # split messages and dates
    chat_messages = re.split(reg_expr, data)[1:]
    dates = re.findall(reg_expr, data)

    # create dataframe
    df = pd.DataFrame({'user_message': chat_messages, 'message_date': dates})
    df['message_date'] = df['message_date'].str.replace('\u202f', ' ', regex=True)
    df['message_date'] = pd.to_datetime(
        df['message_date'],
        format='%m/%d/%y, %I:%M %p - ',
        errors='coerce'
    )
    df.rename(columns={'message_date': 'date'}, inplace=True)

    # separate users and messages
    users = []
    new_messages = []
    for message in df['user_message']:
        entry = re.split('([\w\W]+?):\s', message, maxsplit=1)
        if len(entry) > 2:
            users.append(entry[1])
            new_messages.append(entry[2])
        else:
            users.append('Group_Notifications')
            new_messages.append(entry[0])

    df['user'] = users
    df['message'] = new_messages
    df.drop(columns=['user_message'], inplace=True)

    # extract more date features
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute

    return df
