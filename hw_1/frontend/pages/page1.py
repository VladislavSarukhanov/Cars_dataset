import streamlit as st
import requests


url = 'http://127.0.0.1:8000'

st.set_page_config(page_title="Dataset", layout="wide")

left, right = st.columns([15, 1])
if right.button("Дальше →", type='tertiary', key='forward1'):
    st.switch_page("pages/page2.py")

st.header('Автомобили', text_alignment='center')

df = st.session_state.get('df')
with st.expander('Редактировать датасет'):
    df = st.data_editor(df, num_rows='dynamic')
st.session_state['df'] = df

N = st.number_input(
    'Количество отображаемых автомобилей',
    min_value=10,
    max_value=len(df),
    value=len(df),
    step=10,
    key='number',
    persist_state='session'
)

def reset():
    st.session_state['model'] = 'All models'

year_choice = st.slider(
    'Возраст машины, года',
    min_value=df['vehicle_age'].min(),
    max_value=df['vehicle_age'].max(),
    value=df['vehicle_age'].max(),
    key='year',
    on_change=reset,
    persist_state='session'
)

brands = sorted(df['make'].dropna().unique())
choice1 = st.pills(
    'Марка машины',
    options=brands,
    selection_mode='multi',
    key='brand',
    on_change=reset,
    persist_state='session'
)

if len(choice1) != 0:
    df_brands = df[df['make'].isin(choice1)]
else:
    df_brands = df

df_brands = df_brands[df_brands['vehicle_age'] <= year_choice]

models = sorted(df_brands['model_variant'].dropna().unique())
choice2 = st.selectbox(
    'Модель',
    options=['All models'] + models,
    key='model',
    persist_state='session'
)

if choice2 != 'All models':
    df_models = df_brands[df_brands['model_variant'] == choice2]
else:
    df_models = df_brands

st.write(df_models.head(N))

st.subheader('Избранное')

with st.form('add_wish'):
    name = st.text_input('Идентификатор машины (vehicle_id)')
    r, l = st.columns([1, 10])

    if r.form_submit_button('Добавить', width = 100):
        but1 = requests.post(f'{url}/add_wish',
        json={'vehicle_id': name}
    )
                 
    if l.form_submit_button('Удалить', width = 100):
        but2 = requests.delete(f'{url}/del_wish',
        json={'vehicle_id': name}
    )
                  
    wishes = requests.get(f'{url}/get_wish').json()
    st.dataframe(df[df['vehicle_id'].isin(wishes)])

st.session_state["df_brands"] = df_brands
st.session_state["df_models"] = df_models
st.session_state["choice1"] = choice1
st.session_state["choice2"] = choice2

left, right = st.columns([15, 1])
if right.button("Дальше →", type='tertiary', key='forward2'):
    st.switch_page("pages/page2.py")