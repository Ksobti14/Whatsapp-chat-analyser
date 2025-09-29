import streamlit as st
import preprocessing
import Extract
import matplotlib.pyplot as plt
st.sidebar.title("Whatsapp Chat Analyzer")
#to upload file from computer
uploaded_file=st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data=uploaded_file.getvalue()
    data=bytes_data.decode("utf-8")
    df=preprocessing.preprocessor(data)

    st.dataframe(df)

    #fetch unique users
    users_list=df['user'].unique().tolist()
    users_list.remove('Group_Notifications')
    users_list.sort()
    users_list.insert(0,"Overall",)
    selected_username=st.sidebar.selectbox("Show Analysis wrt",users_list)
    if st.sidebar.button('Show Analysis of Chat'):
        num_messages,words,num_media,num_links=Extract.fetch(selected_username,df)
        col1,col2,col3,col4=st.columns(4)
        with col1:
         st.metric("Total Messages", num_messages)

        with col2:
         st.metric("Total Words", words)
         with col3:
          st.metric("Media Shared", num_media)
        with col4:
          st.metric("Links Shared", num_links)

#finding the users with most messages
        if selected_username=='Overall':
          st.title('Most Frequent Users')
          x,new_df=Extract.fetch_most_freq(df)
          fig,ax=plt.subplots()
          col1,col2,col3=st.columns([3,0.5,2])
          with col1:
            ax.bar(x.index,x.values,color='red')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
          with col3:
            st.dataframe(new_df)