import streamlit as st
import pandas as pd
import plotly.express as px
from style import title_style, kpi_style
from read_clean import df
from sidebar import sidebar


#Web Page Metadata
st.set_page_config(
    page_title= 'Pizza Sales Dashboard',
    page_icon='🍕',
    layout='wide'
)

filter_data = sidebar()

#set_title
# st.title('Pizza Sales Dashboard 🍕') 
st.markdown(title_style(title = 'Pizza Sales Dashboard', icon='🍕'), unsafe_allow_html=True)

#Total Revenue
total_revenue = filter_data['total_price'].sum()

#total_orders
total_orders = filter_data['order_id'].nunique()

#total_pizzas_sold
total_pizzas_sold = filter_data['quantity'].sum() 

#average_order_value
average_order_value = total_revenue / total_orders

#Average_pizzas_per_order
average_pizzas_per_order = total_pizzas_sold/ total_orders


col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    # st.metric('Total Revenue', f'${total_revenue:,.2f}')
    st.markdown(kpi_style('Total Revenue', f'{total_revenue:,.2f}'), unsafe_allow_html=True)
with col2:
#     # st.metric('Total Orders', f'${total_orders}')
    st.markdown(kpi_style('Total Orders', f'{total_orders:,.2f}'), unsafe_allow_html=True)
with col3:
#     # st.metric('Total Pizzas Sold', f'{total_pizzas_sold}')
    st.markdown(kpi_style('Total Pizzas Sold', f'{total_pizzas_sold:,.2f}'), unsafe_allow_html=True)
with col4:
#     # st.metric('Average Order value', f'{average_order_value:,.2f}')
    st.markdown(kpi_style('Average Order Value', f'{average_order_value:,.2f}'), unsafe_allow_html=True)
with col5:
#     # st.metric('Average pizzas per Order', f'{average_pizzas_per_order:,.2f}')
    st.markdown(kpi_style('Average Pizzas Per Order', f'{average_pizzas_per_order:,.2f}'), unsafe_allow_html=True)


# Tabs
overview, time, top_bottom, raw_data = st.tabs([
    'Overview', 'Time Analysis', 'Top/Bottom Analysis', 'Raw Data'
    ])

with overview:
    left, right = st.columns(2)

    with left:
        # % of Sales by Category
        st.subheader('% Sales by Pizza Category',text_alignment= "center")
        cat_pct = filter_data.groupby('pizza_category')['total_price'].sum().reset_index()
        cat_pct['percentage'] = (cat_pct['total_price']/ cat_pct['total_price'].sum()*100).map('{:.2f}%'.format)
        # st.data_editor(cat_pct)
        fig = px.pie(
            cat_pct,
            names = 'pizza_category',
            values= 'total_price',
            hole= 0.6,
            labels= {
                'pizza_category': 'Pizza Category',
                'total_price': 'Total Price'
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        # Total Pizzas Sold By Category
        st.subheader('Total Pizzas Sold by Pizza Category', text_alignment= "center")
        category_sold = filter_data.groupby('pizza_category')['quantity'].sum().reset_index()

        fig = px.bar(
            category_sold,
            x= 'pizza_category',
            y= 'quantity',
            labels= {
                'pizza_category':'Pizza Category',
                'quantity':'Pizza Quantity'
            }
        )

        st.plotly_chart(
            fig, use_container_width=True
        )

    # % Sales by Pizza Size & Category
    size_cat_sales= filter_data.groupby(['pizza_size','pizza_category'])['total_price'].sum().reset_index()

    st.subheader('% Sales by Pizza Size & Category', text_alignment= "center")
    fig = px.bar(
        size_cat_sales,
        x= 'pizza_category',
        y='total_price',
        color = 'pizza_size',
        barmode='group',
        labels = {
            'pizza_size': 'Pizza Size', 
            'total_price': 'Total Price',
            'pizza_category': 'Pizza Category'}
    )
    

    st.plotly_chart(fig, use_container_width=True)