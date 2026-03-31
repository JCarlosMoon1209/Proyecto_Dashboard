import streamlit as st
import pandas as pd
import plotly.graph_objects as go

car_data = pd.read_csv('vehicles_us.csv')

st.header('Análisis de autos anunciados para venta')

#Crear un botón streamlit
#hist_button = st.button('Construir Histograma')
hist_check = st.checkbox("Hacer histograma de cantidad de millas recorridas de los autos")
if  hist_check:
    #Escribir un mensaje en la aplicación
    st.write('Creación de un histograma con la distribución de autos seguún las millas recorridas')

    #Crear un histograma utilizando plotly
    #Se crea una figura vacía y luego se añade un rastro de histograma
    fig =go.Figure(data=[go.Histogram(x=car_data['odometer'])])

    fig.update_xaxes(title_text='Millas recorridas')
    fig.update_yaxes(title_text='Distribución')

    #Puedes añadir un titulo al gráfico
    fig.update_layout(title_text='Distribución del Odometro')

    #Mostrar el gráfico de Plotly interactivo en la aplicación
    #'use_containar_width=True' ajusta el anch del gráfico al contenedor
    st.plotly_chart(fig, width='stretch')

#scatt_button = st.button('Construir diagrama de Dispersion Millas vs Precio')
scatt_check = st.checkbox('Hacer una distribución de la distancia recorrida vs el precio del auto')
if  scatt_check:

    st.write('Creación de un diagrama de dispersión')

    #creación de una figura guardando el rastro de un gráfico de dispersión
    fig2 = go.Figure(data= [go.Scatter(x=car_data['odometer'], y= car_data['price'], mode='markers')])
    fig2.update_xaxes(title_text= 'Millas Recorridas')
    fig2.update_yaxes(title_text='Precio')

    st.plotly_chart(fig2, width='stretch')


#Hacemos una lista de los modelos existentes en la base de datos y lo guardamos e una variable
model = car_data['model'].unique()


#Agregamos un subtitulo
st.subheader('Busqueda de autos según precio y modelo' )

#insertamos unos sliders para seleccionar el rango de precios
min_price_slider = st.slider('Precio Mínimo', min_value=1000, max_value=400000, step=500 )
max_price_slider = st.slider('Precio Máximo', min_value=400000, max_value=1000, step=500 )

#agregar una selectbox para escoger el modelo con el que se requiere filtrar la informacion
model_selectbox = st.selectbox('Seleciona el modelo', options= model)

st.dataframe(car_data.query('price>=@min_price_slider and price<=@max_price_slider and model==@model_selectbox' ) )


                     
