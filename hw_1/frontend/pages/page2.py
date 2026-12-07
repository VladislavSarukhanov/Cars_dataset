import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(page_title="Analyze", layout="wide")

df = st.session_state.get('df')
choice1 = st.session_state.get('choice1', [])
choice2 = st.session_state.get('choice2', 'All models')

left, right = st.columns(2)
if left.button("← Назад", type='tertiary', key='back1'):
    st.switch_page("pages/page1.py")

if len(choice1):
    st.header(', '.join(choice1), text_alignment='center')
else:
    st.header('Все марки', text_alignment='center')
st.subheader('1. Зависимость изменения цены от возраста машины', text_alignment='center')
st.text('Зависимость представлена для выбранных марок или всех марок')

df_brands = st.session_state.get('df_brands', df)

@st.cache_data
def cache_grouped1(df_brands: pd.DataFrame) -> pd.DataFrame:
    return (
        df_brands.groupby(['make', 'vehicle_age'], as_index=False)['depreciation']
        .mean().sort_values('vehicle_age')
    )

grouped1 = cache_grouped1(df_brands)

figure1 = px.line(
    grouped1,
    x='vehicle_age',
    y='depreciation',
    color='make',
    markers=True,
    labels={'vehicle_age': 'Возраст машины, года', 'depreciation': 'Обесценивание, %',}
)

figure1.update_layout(legend=dict(orientation='h', y=-0.2), hovermode='x unified')

st.plotly_chart(figure1)

st.caption(
    'Рис.1. Зависимость изменения цены от возраста машины',
    help='Для показателя обесценивания взято среднее арифметическое, т.к. оно лучше отражает рыночную динамику цен'
)

st.subheader('2. Зависимость количества поломок от предыдущего количества владельцев', text_alignment='center')
st.text('Зависимость представлена для выбранных марок или всех марок')

@st.cache_data
def cache_grouped2(df_brands: pd.DataFrame) -> pd.DataFrame:
    return (
        df_brands.groupby(['make', 'breakdown_count'], as_index=False)['number_of_previous_owners'].median()
    )

grouped2 = cache_grouped2(df_brands)

st.bar_chart(
    data=grouped2,
    x='breakdown_count',
    y='number_of_previous_owners',
    x_label='Количество поломок',
    y_label='Количество владельцев, чел.',
    color='make',
    horizontal=True,
    sort='-breakdown_count',
    stack='layered'
)

st.caption(
    'Рис.2. Зависимость количества поломок от предыдущего количества владельцев',
    help='Для количества владельцев использована медиана, т.к. она позволяет избежать искажения из-за редких случаев'
)

st.subheader('3. Зависимость средней рыночной цены от оцениваемого риска поломок', text_alignment='center')
st.text('Зависимость представлена для конкретной модели или всех моделей конкретной марки')

if len(choice1) == 1:
    df_models = st.session_state.get('df_models', df)

    if choice2 != 'All models':
        scatter_data = df_models
    else:
        @st.cache_data
        def cache_grouped3(df_models: pd.DataFrame) -> pd.DataFrame:
            return (
                df_models.groupby(['make', 'model_variant'], as_index=False)[['accident_risk_score', 'avg_market_price']].mean()
            )
        
        grouped3 = cache_grouped3(df_models)
        scatter_data = grouped3
    
    figure3 = px.scatter(
        scatter_data,
        x='accident_risk_score',
        y='avg_market_price',
        color='model_variant',
        size='avg_market_price',
        labels={'accident_risk_score': 'Риск поломок, %', 'avg_market_price': 'Средняя рыночная цена, руб.'}
    )

    figure3.update_layout(height=700, legend=dict(orientation='h', y=-0.4))

    st.plotly_chart(figure3)

    st.caption(
        'Рис.3. Зависимость средней рыночной цены от оцениваемого риска поломок',
        help='Для риска поломок и рыночной цены взято среднее арифметическое, т.к. оно лучше отражает возможность аварии'
    )
else:
    st.info('Выберите конкретную марку автомобиля')

left, right = st.columns(2)
if left.button("← Назад", type='tertiary', key='back2'):
    st.switch_page("pages/page1.py")