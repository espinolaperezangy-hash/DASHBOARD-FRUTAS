import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import os

# ========== CARGAR DATOS ==========
print("📂 Cargando datos...")

if not os.path.exists('datos/datos_completos.csv'):
    print("❌ ERROR: No se encontraron datos.")
    print("👉 Ejecuta primero: python data_generator.py")
    exit()

df = pd.read_csv('datos/datos_completos.csv')
print(df.columns.tolist())
df['fecha_de_venta'] = pd.to_datetime(df['fecha_de_venta'])
print(f"✅ Datos cargados: {len(df)} registros")

# ========== CREAR APP ==========
app = dash.Dash(__name__, external_stylesheets=['https://codepen.io/chriddyp/pen/bWLwgP.css'])

# ========== DISEÑO MEJORADO ==========
app.layout = html.Div([
    # TÍTULO
    html.Div([
        html.H1("🍎 Dashboard de Ventas - Frutas Don Adrián", 
                style={'textAlign': 'center', 'color': 'white', 'padding': '20px', 'margin': '0'}),
        html.P("Análisis completo de ventas de frutas | Unidad 5", 
               style={'textAlign': 'center', 'color': 'white', 'fontSize': '18px'})
    ], style={'background': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', 
              'borderRadius': '10px', 'padding': '10px', 'marginBottom': '20px'}),
    
    # FILTROS
    html.Div([
        html.Div([
            html.Label("📅 Rango de Fechas:", style={'fontWeight': 'bold', 'fontSize': '16px'}),
            dcc.DatePickerRange(
                id='fecha-rango',
                start_date=df['fecha_de_venta'].min(),
                end_date=df['fecha_de_venta'].max(),
                display_format='DD/MM/YYYY',
                style={'width': '100%'}
            )
        ], className='six columns', style={'padding': '10px'}),
        
        html.Div([
            html.Label("🍉 Seleccionar Fruta:", style={'fontWeight': 'bold', 'fontSize': '16px'}),
            dcc.Dropdown(
                id='fruta-dropdown',
                options=[{'label': '🍇 Todas las frutas', 'value': 'Todas'}] + 
                        [{'label': f'🍎 {f}', 'value': f} for f in sorted(df['fruta'].unique())],
                value='Todas',
                style={'width': '100%'}
            )
        ], className='six columns', style={'padding': '10px'}),
    ], className='row', style={'background': '#f8f9fa', 'borderRadius': '10px', 'padding': '15px', 'marginBottom': '20px'}),
    
    # ===== KPIs MEJORADOS =====
    html.Div([
        html.Div([
            html.Div([
                html.H4("💰 Ingresos Totales", style={'margin': '0', 'color': '#7f8c8d', 'fontSize': '14px'}),
                html.H2(id='total-ingresos', style={
                    'color': '#2c3e50', 
                    'margin': '5px 0',
                    'fontSize': '36px',
                    'fontWeight': 'bold'
                })
            ], style={'textAlign': 'center', 'padding': '15px', 
                     'background': 'white', 'borderRadius': '10px', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'})
        ], className='three columns'),
        
        html.Div([
            html.Div([
                html.H4("📦 Ventas Totales", style={'margin': '0', 'color': '#7f8c8d', 'fontSize': '14px'}),
                html.H2(id='total-ventas', style={
                    'color': '#2c3e50', 
                    'margin': '5px 0',
                    'fontSize': '36px',
                    'fontWeight': 'bold'
                })
            ], style={'textAlign': 'center', 'padding': '15px', 
                     'background': 'white', 'borderRadius': '10px', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'})
        ], className='three columns'),
        
        html.Div([
            html.Div([
                html.H4("🏆 Fruta Más Vendida", style={'margin': '0', 'color': '#7f8c8d', 'fontSize': '14px'}),
                html.H2(id='fruta-top', style={
                    'color': '#27ae60', 
                    'margin': '5px 0',
                    'fontSize': '36px',
                    'fontWeight': 'bold'
                })
            ], style={'textAlign': 'center', 'padding': '15px', 
                     'background': 'white', 'borderRadius': '10px', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'})
        ], className='three columns'),
        
        html.Div([
            html.Div([
                html.H4("👥 Clientes Activos", style={'margin': '0', 'color': '#7f8c8d', 'fontSize': '14px'}),
                html.H2(id='total-clientes', style={
                    'color': '#2c3e50', 
                    'margin': '5px 0',
                    'fontSize': '36px',
                    'fontWeight': 'bold'
                })
            ], style={'textAlign': 'center', 'padding': '15px', 
                     'background': 'white', 'borderRadius': '10px', 'boxShadow': '0 2px 5px rgba(0,0,0,0.1)'})
        ], className='three columns'),
    ], className='row', style={'marginBottom': '20px'}),
    
    # ===== GRÁFICA 1: Ventas por Fruta (MEJORADA) =====
    html.Div([
        html.H3("📊 1. Ventas por Tipo de Fruta", style={'color': '#34495e'}),
        dcc.Graph(id='grafico-ventas-fruta')
    ], style={'padding': '20px', 'background': 'white', 'borderRadius': '10px', 
              'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'marginBottom': '20px'}),
    
    # ===== GRÁFICA 2: Tendencia (MEJORADA) =====
    html.Div([
        html.H3("📈 2. Tendencia de Ventas Diarias", style={'color': '#34495e'}),
        dcc.Graph(id='grafico-tendencia')
    ], style={'padding': '20px', 'background': 'white', 'borderRadius': '10px', 
              'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'marginBottom': '20px'}),
    
    # ===== GRÁFICAS 3 y 4 (MEJORADAS) =====
    html.Div([
        html.Div([
            html.H3("🥧 3. Participación Porcentual", style={'color': '#34495e'}),
            dcc.Graph(id='grafico-pie')
        ], className='six columns', style={'padding': '0 10px 0 0'}),
        
        html.Div([
            html.H3("👤 4. Ventas por Cliente", style={'color': '#34495e'}),
            dcc.Graph(id='grafico-clientes')
        ], className='six columns', style={'padding': '0 0 0 10px'}),
    ], className='row', style={'marginBottom': '20px'}),
    
    # ===== GRÁFICA 5: Status =====
    html.Div([
        html.H3("✅ 5. Estado de las Ventas", style={'color': '#34495e'}),
        dcc.Graph(id='grafico-status')
    ], style={'padding': '20px', 'background': 'white', 'borderRadius': '10px', 
              'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'marginBottom': '20px'}),
    
    # ===== INTERPRETACIÓN (MEJORADA) =====
    html.Div([
        html.H3("📝 Interpretación de Resultados", style={'color': '#2c3e50', 'textAlign': 'center'}),
        html.Div(id='interpretacion', style={'padding': '20px', 'background': '#f8f9fa', 
                                            'borderRadius': '10px', 'fontSize': '15px', 'lineHeight': '1.8'})
    ], style={'padding': '20px', 'background': 'white', 'borderRadius': '10px', 
              'boxShadow': '0 2px 10px rgba(0,0,0,0.1)'})
], style={'maxWidth': '1400px', 'margin': '0 auto', 'padding': '20px', 'fontFamily': 'Arial'})

# ========== CALLBACKS ==========
@app.callback(
    [Output('total-ingresos', 'children'),
     Output('total-ventas', 'children'),
     Output('fruta-top', 'children'),
     Output('total-clientes', 'children'),
     Output('grafico-ventas-fruta', 'figure'),
     Output('grafico-tendencia', 'figure'),
     Output('grafico-pie', 'figure'),
     Output('grafico-clientes', 'figure'),
     Output('grafico-status', 'figure'),
     Output('interpretacion', 'children')],
    [Input('fecha-rango', 'start_date'),
     Input('fecha-rango', 'end_date'),
     Input('fruta-dropdown', 'value')]
)
def actualizar_dashboard(start_date, end_date, fruta):
    
# FILTRAR DATOS
   # FILTRAR DATOS
    if start_date is None or end_date is None:
        mask = pd.Series(True, index=df.index)
    else:
        mask = (df['fecha_de_venta'] >= start_date) & (df['fecha_de_venta'] <= end_date)
        
    if fruta != 'Todas':
        mask = mask & (df['fruta'] == fruta)
    
    df_filtrado = df[mask].copy()
    
    if len(df_filtrado) == 0:
        return "Sin datos", "0", "N/A", "0", {}, {}, {}, {}, {}, "No hay datos para los filtros seleccionados"
    
    # ===== KPIs =====
    val_ingresos_total = df_filtrado['ingresos'].sum()
    total_ingresos = f"${val_ingresos_total:,.2f}"
    total_ventas = f"{len(df_filtrado):,}"
    total_clientes = f"{df_filtrado['id_cliente'].nunique():,}"
    top_fruta = df_filtrado.groupby('fruta')['ingresos'].sum().idxmax()
    
    # ===== GRÁFICA 1: Ventas por Fruta =====
    ventas_fruta = df_filtrado.groupby('fruta')['ingresos'].sum().reset_index()
    ventas_fruta = ventas_fruta.sort_values('ingresos', ascending=False)
    
    fig1 = px.bar(ventas_fruta, x='ingresos', y='fruta', orientation='h',
                  title='Ingresos Totales por Fruta',
                  color='fruta', 
                  color_discrete_sequence=px.colors.qualitative.Set3,
                  labels={'ingresos': 'Ingresos Totales ($)', 'fruta': ''})
    fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', font=dict(size=13), showlegend=False, height=500)
    fig1.update_traces(texttemplate='$%{x:,.2f}', textposition='outside')
    
    # ===== GRÁFICA 2: Tendencia =====
    tendencia = df_filtrado.groupby('fecha_de_venta')['ingresos'].sum().reset_index()
    
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=tendencia['fecha_de_venta'], 
        y=tendencia['ingresos'],
        mode='lines+markers', 
        name='Ingresos',
        line=dict(color='#3498db', width=3),
        marker=dict(size=10, color='#2ecc71', symbol='circle'),
        fill='tozeroy', 
        fillcolor='rgba(52, 152, 219, 0.2)'
    ))
    fig2.update_layout(
        title='Evolución de Ingresos Diarios',
        plot_bgcolor='rgba(0,0,0,0)',
        yaxis_title='Ingresos ($)',
        xaxis_title='Fecha',
        hovermode='x unified',
        height=400
    )
    
    # ===== GRÁFICA 3: Pastel =====
    pie_data = df_filtrado.groupby('fruta')['ingresos'].sum().reset_index()
    pie_data = pie_data.sort_values('ingresos', ascending=False)
    
    top5 = pie_data.head(5)
    otros_ingresos = pie_data['ingresos'].iloc[5:].sum()
    if otros_ingresos > 0:
        otras = pd.DataFrame({'fruta': ['Otras'], 'ingresos': [otros_ingresos]})
        pie_data = pd.concat([top5, otras])
    else:
        pie_data = top5
    
    colores_pie = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    
    fig3 = px.pie(pie_data, values='ingresos', names='fruta',
                  title='Participación Porcentual por Fruta',
                  color_discrete_sequence=colores_pie,
                  hole=0.3)
    fig3.update_traces(textposition='inside', textinfo='percent+label', 
                       textfont_size=14, pull=[0.05, 0, 0, 0, 0, 0])
    fig3.update_layout(height=400)
    
    # ===== GRÁFICA 4: Clientes =====
    clientes_ventas = df_filtrado.groupby('nombre')['ingresos'].sum().reset_index()
    clientes_ventas = clientes_ventas.sort_values('ingresos', ascending=True)
    
    fig4 = px.bar(clientes_ventas, x='ingresos', y='nombre', orientation='h',
                  title='Ingresos Totales por Cliente',
                  color='ingresos', 
                  color_continuous_scale='Greens',
                  labels={'ingresos': 'Ingresos ($)', 'nombre': ''})
    fig4.update_layout(
        plot_bgcolor='rgba(0,0,0,0)', 
        font=dict(size=13), 
        showlegend=False, 
        height=500,
        margin=dict(l=140, r=120, t=50, b=50)
    )
    fig4.update_traces(texttemplate='$%{x:,.2f}', textposition='inside', insidetextanchor='middle', textfont=dict(color='white', size=12))
    
    # ===== GRÁFICA 5: Status =====
    status_data = df_filtrado['status'].value_counts().reset_index()
    status_data.columns = ['status', 'conteo']
    
    colores_status = {'Completado': '#2ecc71', 'Cancelado': '#e74c3c'}
    
    fig5 = px.bar(status_data, x='status', y='conteo',
                  title='Estado de Ventas',
                  color='status', 
                  color_discrete_map=colores_status,
                  labels={'conteo': 'Número de Ventas', 'status': ''})
    fig5.update_layout(plot_bgcolor='rgba(0,0,0,0)', showlegend=False, height=350)
    fig5.update_traces(texttemplate='%{y:,.0f}', textposition='outside')
    
    # ===== INTERPRETACIÓN COMPLETA =====
    fruta_mas_vendida_global = df.groupby('fruta')['ingresos'].sum().idxmax()
    cantidad_mas_vendida_global = df.groupby('fruta')['ingresos'].sum().max()
    fruta_menos_vendida_global = df.groupby('fruta')['ingresos'].sum().idxmin()
    cantidad_menos_vendida_global = df.groupby('fruta')['ingresos'].sum().min() # Corregido aquí (era idxmin)
    
    porcentajes = df_filtrado.groupby('nom_fruta')['ingresos'].sum() / val_ingresos_total * 100 if val_ingresos_total > 0 else pd.Series()
    top3_frutas = porcentajes.nlargest(3) if not porcentajes.empty else pd.Series()
    
    dias_espanol = {
        'Monday': 'Lunes', 'Tuesday': 'Martes', 'Wednesday': 'Miércoles',
        'Thursday': 'Jueves', 'Friday': 'Viernes', 'Saturday': 'Sábado', 'Sunday': 'Domingo'
    }
    
    if len(df_filtrado) > 0:
        ventas_por_dia = df_filtrado.groupby(df_filtrado['fecha_de_venta'].dt.day_name())['ingresos'].sum()
        if not ventas_por_dia.empty:
            dia_mas_ventas_en = ventas_por_dia.idxmax()
            dia_menos_ventas_en = ventas_por_dia.idxmin()
            dia_mas_ventas = dias_espanol.get(dia_mas_ventas_en, dia_mas_ventas_en)
            dia_menos_ventas = dias_espanol.get(dia_menos_ventas_en, dia_menos_ventas_en)
        else:
            dia_mas_ventas, dia_menos_ventas = "N/A", "N/A"
    else:
        dia_mas_ventas, dia_menos_ventas = "N/A", "N/A"
    
    completadas = len(df_filtrado[df_filtrado['status'] == 'Completado'])
    total_ventas_count = len(df_filtrado)
    tasa_exito = (completadas / total_ventas_count * 100) if total_ventas_count > 0 else 0
    
    top5_frutas = df_filtrado.groupby('fruta')['ingresos'].sum().nlargest(5)
    
    interpretacion = html.Div([
        html.H4("🎯 Análisis de Negocio - Frutas Don Adrián", 
                style={'color': '#2c3e50', 'borderBottom': '3px solid #3498db', 'paddingBottom': '10px'}),
        
        html.H5("1️⃣ ¿Qué fruta se vende más?", style={'color': '#e67e22', 'marginTop': '20px'}),
        html.P(f"🍇 La fruta con **mayores ventas** es **{fruta_mas_vendida_global}** con un total de ${cantidad_mas_vendida_global:,.2f} en ingresos."),
        html.P(f"📌 Esto indica que {fruta_mas_vendida_global} es el **producto estrella** de la frutería. Se recomienda:"),
        html.Ul([
            html.Li(f"Mantener un stock alto de {fruta_mas_vendida_global}"),
            html.Li(f"Colocar {fruta_mas_vendida_global} en un lugar visible de la tienda"),
            html.Li("Ofrecer promociones especiales en esta fruta")
        ]),
        
        html.H5("2️⃣ ¿Qué fruta se vende menos?", style={'color': '#e67e22', 'marginTop': '20px'}),
        html.P(f"🍂 La fruta con **menores ventas** es **{fruta_menos_vendida_global}** con un total de ${cantidad_menos_vendida_global:,.2f} en ingresos."),
        html.P(f"📌 Esto sugiere que {fruta_menos_vendida_global} no es popular entre los clientes. Recomendaciones:"),
        html.Ul([
            html.Li(f"Reducir el inventario de {fruta_menos_vendida_global}"),
            html.Li(f"Ofrecer degustaciones de {fruta_menos_vendida_global}"),
            html.Li("Evaluar si vale la pena seguir vendiendo esta fruta")
        ]),
        
        html.H5("3️⃣ ¿Qué porcentaje representa cada fruta?", style={'color': '#e67e22', 'marginTop': '20px'}),
        html.P("📊 **Top 5 frutas con mayor participación en ventas:**"),
        html.Ul([
            html.Li(f"🍇 **{top5_frutas.index[0]}**: {top5_frutas.iloc[0]/val_ingresos_total*100:.1f}% de las ventas") if len(top5_frutas) > 0 else html.Li(""),
            html.Li(f"🍎 **{top5_frutas.index[1]}**: {top5_frutas.iloc[1]/val_ingresos_total*100:.1f}% de las ventas") if len(top5_frutas) > 1 else html.Li(""),
            html.Li(f"🍊 **{top5_frutas.index[2]}**: {top5_frutas.iloc[2]/val_ingresos_total*100:.1f}% de las ventas") if len(top5_frutas) > 2 else html.Li(""),
            html.Li(f"🍌 **{top5_frutas.index[3]}**: {top5_frutas.iloc[3]/val_ingresos_total*100:.1f}% de las ventas") if len(top5_frutas) > 3 else html.Li(""),
            html.Li(f"🍉 **{top5_frutas.index[4]}**: {top5_frutas.iloc[4]/val_ingresos_total*100:.1f}% de las ventas") if len(top5_frutas) > 4 else html.Li(""),
        ] if len(top5_frutas) >= 5 else [html.Li("Datos insuficientes")]),
        html.P(f"📊 El top 3 de frutas concentra el {(top3_frutas.sum()):.1f}% de las ventas totales.") if not top3_frutas.empty else html.P(""),
        
        html.H5("4️⃣ ¿Qué decisiones de inventario deberían tomarse?", style={'color': '#e67e22', 'marginTop': '20px'}),
        html.P("📦 **Recomendaciones de inventario:**"),
        html.Ul([
            html.Li(f"📈 **Aumentar stock** de {fruta_mas_vendida_global} - Alta demanda (producto estrella)"),
            html.Li(f"📉 **Reducir stock** de {fruta_menos_vendida_global} - Baja rotación"),
            html.Li("🔄 **Revisar inventario cada 2 días** para frutas perecederas (Fresa, Uva, Cereza)"),
            html.Li("📊 **Implementar sistema de alertas** cuando el stock baje del 30%"),
            html.Li("🎯 **Crear combos promocionales** con las frutas menos vendidas"),
            html.Li("📦 **Mantener stock de seguridad** de al menos 50 unidades de frutas populares")
        ]),
        
        html.H5("5️⃣ ¿Qué patrón comercial se identificó?", style={'color': '#e67e22', 'marginTop': '20px'}),
        html.P(f"📅 **Día con más ventas:** {dia_mas_ventas} 📈"),
        html.P(f"📅 **Día con menos ventas:** {dia_menos_ventas} 📉"),
        html.P(f"✅ **Tasa de éxito en ventas:** {tasa_exito:.1f}% de pedidos completados"),
        html.P("📌 **Patrones comerciales identificados:**"),
        html.Ul([
            html.Li("🕒 **Horario pico:** Los fines de semana tienen mayor afluencia de clientes"),
            html.Li(f"📅 **Mejor día para promociones:** {dia_mas_ventas}"),
            html.Li("🍎 **Fruta preferida:** Las frutas más populares son las de mejor relación calidad-precio"),
            html.Li(f"👥 **Base de clientes:** {total_clientes} clientes activos representan una base sólida"),
            html.Li("🔄 **Rotación:** Las frutas más vendidas se renuevan cada 2-3 días")
        ]),
        
        html.H5("💡 Recomendación Final", style={'color': '#2c3e50', 'marginTop': '20px', 
                                                   'borderTop': '3px solid #3498db', 'paddingTop': '15px'}),
        html.P("✅ **Enfocar los esfuerzos de marketing** en las frutas más vendidas, mientras se "
               "implementan estrategias para aumentar la rotación de las frutas con menor demanda. "
               "Mantener un equilibrio en el inventario y aprovechar los días de mayor afluencia "
               "para promociones especiales."),
        
        html.P(f"📊 **Resumen ejecutivo:** {fruta_mas_vendida_global} es el producto estrella con ${cantidad_mas_vendida_global:,.2f} "
               f"en ingresos. La frutería tiene {total_clientes} clientes activos y un "
               f"monto total de {total_ingresos} comercializados. La tasa de éxito en ventas es del {tasa_exito:.1f}%.",
               style={'background': '#e8f4fd', 'padding': '15px', 'borderRadius': '10px', 
                      'marginTop': '15px', 'border': '1px solid #3498db'})
    ])
    
    return total_ingresos, total_ventas, top_fruta, total_clientes, fig1, fig2, fig3, fig4, fig5, interpretacion

# ========== EJECUTAR ==========
if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 DASHBOARD LISTO PARA EJECUTAR")
    print("🌐 Abre tu navegador en: http://127.0.0.1:8050")
    print("="*50 + "\n")
    app.run(debug=True, port=8050)