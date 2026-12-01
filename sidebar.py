import streamlit as st
from read_clean import read__csv_data 

df= read__csv_data()

# Sidebar
def sidebar():
    st.sidebar.header(
        'Filter Data'
    )

    #Filter Data using Pizza Size
    sizes = df['pizza_size'].unique()
    filter_sizes = st.sidebar.multiselect(
        'Pizza Size',
        options=sizes,
        default=sizes
        )

    #Filter Data using Pizza Category
    categories = df['pizza_category'].unique()
    filter_categories = st.sidebar.multiselect(
        'Pizza Category',
        options = categories,
        default= categories
    )

    #Conditional Filtering
    filter_data = df[
        (df['pizza_category']).isin(filter_categories) & (df['pizza_size'].isin(filter_sizes))
    ]
    if filter_data.empty:
        st.toast(':red[Filter Data Field Cannot be Empty]')

    return filter_data
