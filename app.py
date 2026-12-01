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

with time:
    left, right = st.columns(2)

    with left:
        daily_trend = filter_data.groupby('Order_Day')['total_price'].sum().reset_index()
        st.subheader('Sales by Day of the Week', text_alignment='center')
        fig= px.bar(
            daily_trend,
            x='Order_Day',
            y='total_price',
            labels = {
                'Order_Day': 'Order Day',
                'total_price': 'Total Price'
            },
        )

        st.plotly_chart(fig, width='content')

    with right:
        hourly_trend = filter_data.groupby('Order_Hour')['total_price'].sum().reset_index()
        x='Order_Hour'
        st.subheader('Sales by Hour of the Day', text_alignment='center')
        fig= px.line(
            hourly_trend,
            x='Order_Hour',
            y='total_price',
            markers = 'o',
            labels = {
                'Order_Hour': 'Order Hour',
                'total_price': 'Total Price'
            },
        )
        fig.update_xaxes(
             dtick=1
        )
        st.plotly_chart(fig, width='content')

    #Monthly Chart
    monthly_trend = filter_data.groupby('Order_Month').agg(
        Total_Revenue = ('total_price', 'sum'),
        Total_Orders = ('order_id', 'nunique')
    ).reset_index()

    fig= px.line(
        monthly_trend,
        x='Order_Month',
        y='Total_Revenue',
        markers='o'
    )
    fig.add_bar(
        x=monthly_trend['Order_Month'],
        y=monthly_trend['Total_Orders'],
        yaxis='y2',
        name='Orders',
        opacity=0.6,
    )

    fig.update_layout(
        yaxis=dict(title = 'Total Revenue'),
        yaxis2=dict(title = 'Total Orders', overlaying='y', side='right'),

        hovermode='x unified'
    )

    st.plotly_chart(fig)

with top_bottom:
    first, second = st.columns(2)
    with first: #number selection
        number = st.slider('Number of Pizzas', 5, 10)

    with second:
        data_dict = {'Total_Price': 'Total Revenue', 'Total_Orders': 'Total Orders'}
        data= st.radio(
            'Select Data',
            options=data_dict.keys(),
            format_func= lambda x: data_dict.get(x)
        )

    left, right = st.columns(2)
    with left:
        top_5 = filter_data.groupby('pizza_name').agg(
            Total_Price = ('total_price','sum'),
            Total_Orders = ('order_id','nunique')
        ).reset_index().sort_values(by=data, ascending=False).head(number)
            
        st.subheader(f'Top {number} Best Selling Pizzas by {data_dict.get(data)}', width='content')
        fig=px.bar(
            top_5,
            x=data,
            y='pizza_name'
        )

        st.plotly_chart(fig)

    with right:
        bottom_5 = filter_data.groupby('pizza_name').agg(
            Total_Price = ('total_price','sum'),
            Total_Orders = ('order_id','nunique')
        ).reset_index().sort_values(by=data, ascending=True).head(number)

        st.subheader(f'Bottom {number} Worst Selling Pizzas by {data_dict.get(data)}')
        fig=px.bar(
            bottom_5,
            x=data,
            y='pizza_name'
        )

        st.plotly_chart(fig)

    tree = filter_data.groupby(['pizza_category', 'pizza_size','pizza_name']).agg(
        total_price = ('total_price', 'sum'),
        total_orders = ('order_id', 'nunique')
    ).reset_index()

    fig = px.treemap(
        tree,
        path= ['pizza_category', 'pizza_size','pizza_name'],
        values = 'total_price'
    )

    st.plotly_chart(fig)

with raw_data:
    filter_data = filter_data.drop(columns= ['Order_Day','Order_Hour', 'Order_Month', 'month_num'])
    with st.form('Filter Data'):
        input_data = st.text_input('Search', placeholder='Eg: The Greek Pizza')
        submitted = st.form_submit_button('Search Pizza')
    
    if input_data or submitted:
        filter_data[filter_data['pizza_name'].str.contains(input_data, case=False)]
    else:
        st.dataframe(filter_data)


    

