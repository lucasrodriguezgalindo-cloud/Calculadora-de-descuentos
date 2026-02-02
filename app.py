import streamlit as st

# 1. Configuración de la página
st.set_page_config(page_title="Salud 3º ESO", page_icon="🏥")

# Título y Descripción
st.title("🖩Calculadora de rebajas")
st.markdown("Bienvenido. Introduce el precio original y sus respectivos descuentos.")
st.write("---") # Línea separadora
# 2. Entrada de Datos (Barra Lateral)
st.sidebar.header("Tus Datos")
precio_original = st.sidebar.number_input("Tu precio ($)", min_value=0, max_value=200, value=60)
descuento = st.sidebar.slider("Tu descuento (%)", 0, 100, 20, 1)
# 3. Botón de Cálculo y Lógica
if st.button("Calcular ahora"):
     # Fórmula Matemática: Peso entre altura al cuadrado
    ahorro = precio_original * (descuento / 100)
    precio_final = precio_original - ahorro
    
    # 4. Mostrar Resultado con Diseño
    col1, col2 = st.columns(2)
    with col1:
        # Usamos metric para que el número se vea grande
        st.success("Esta es tu rebaja")
        st.metric(label="Su precio final es:", value=f"{precio_original:.2f}")
        
    with col2:
        # Usamos condicionales (if/elif/else) para el diagnóstico
        if descuento > 50:
            st.warning("¡Gran descuento!")
