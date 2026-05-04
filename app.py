import streamlit as st
import numpy as np
import sympy as sp
from signal_core import SignalCore
from plot_utils import plot_signals

st.set_page_config(page_title="Calculadora de Sinais e Sistemas", layout="wide", page_icon="📈")

# Estilos personalizados
st.markdown("""
<style>
.main-title {
    font-size: 2.5rem;
    color: #4facf7;
    text-align: center;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>📈 Calculadora de Sinais e Sistemas</h1>", unsafe_allow_html=True)

# Inicializar estado da sessão
if 'signals' not in st.session_state:
    st.session_state.signals = {}

# Layout principal
col_sidebar, col_main = st.columns([1, 3])

with col_sidebar:
    st.header("1. 📌 Entrada de Sinais")
    st.info("Dica: Use 't' para sinais contínuos e 'n' para sinais discretos. Exemplos: sen(t), e^(-t), t^2, sen(n)")
    
    with st.form("add_signal_form"):
        signal_name = st.text_input("Nome do Sinal (ex: f, g, x)", value="f")
        signal_expr = st.text_input("Expressão (ex: sen(t) + t)", value="sen(t)")
        is_discrete = st.checkbox("Sinal Discreto (Tempo discreto)")
        var_name = 'n' if is_discrete else 't'
        
        submitted = st.form_submit_button("Adicionar Sinal")
        if submitted:
            try:
                sig = SignalCore(signal_expr, var_name=var_name, is_discrete=is_discrete)
                st.session_state.signals[signal_name] = sig
                st.success(f"Sinal {signal_name}({var_name}) adicionado!")
            except Exception as e:
                st.error(f"Erro ao adicionar sinal: {e}")
                
    if st.session_state.signals:
        st.subheader("Sinais Cadastrados:")
        for s_name, s_obj in list(st.session_state.signals.items()):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.latex(f"{s_name}({s_obj.var_name}) = {s_obj.get_latex()}")
            with col2:
                if st.button("X", key=f"del_{s_name}"):
                    del st.session_state.signals[s_name]
                    st.rerun()

    st.markdown("---")
    st.header("2. ➕ Operações e Transformações")
    if len(st.session_state.signals) > 0:
        operation_type = st.selectbox("Tipo de Operação", ["Transformação (1 sinal)", "Operação (2 sinais)"])
        
        if operation_type == "Transformação (1 sinal)":
            sig_sel = st.selectbox("Selecione o Sinal", list(st.session_state.signals.keys()))
            transform_type = st.selectbox("Transformação", ["Reflexão ( t -> -t )", "Deslocamento ( t -> t - t0 )"])
            t0 = 0.0
            if transform_type == "Deslocamento ( t -> t - t0 )":
                t0 = st.number_input("Valor de t0 (Atraso se > 0, Adiantamento se < 0)", value=1.0)
                
            new_name = st.text_input("Nome do Novo Sinal", value=f"{sig_sel}_transf")
            
            if st.button("Aplicar Transformação"):
                sig_obj = st.session_state.signals[sig_sel]
                if transform_type == "Reflexão ( t -> -t )":
                    new_sig = sig_obj.reflect()
                else:
                    new_sig = sig_obj.shift(t0)
                st.session_state.signals[new_name] = new_sig
                st.rerun()
                
        else:
            if len(st.session_state.signals) >= 2:
                sig1 = st.selectbox("Sinal 1", list(st.session_state.signals.keys()))
                sig2 = st.selectbox("Sinal 2", list(st.session_state.signals.keys()), index=1)
                op = st.selectbox("Operação", ["Soma (+)", "Subtração (-)", "Produto (*)", "Divisão (/)"])
                new_name = st.text_input("Nome do Novo Sinal", value="h")
                
                if st.button("Calcular Operação"):
                    s1_obj = st.session_state.signals[sig1]
                    s2_obj = st.session_state.signals[sig2]
                    
                    if op == "Soma (+)":
                        new_sig = s1_obj + s2_obj
                    elif op == "Subtração (-)":
                        new_sig = SignalCore(str(s1_obj.expr - s2_obj.expr), s1_obj.var_name, s1_obj.is_discrete)
                    elif op == "Produto (*)":
                        new_sig = s1_obj * s2_obj
                    elif op == "Divisão (/)":
                        new_sig = s1_obj / s2_obj
                        
                    st.session_state.signals[new_name] = new_sig
                    st.rerun()
            else:
                st.warning("Adicione pelo menos 2 sinais para fazer operações.")

with col_main:
    st.header("📊 Visualização Gráfica")
    
    col_t1, col_t2, col_t3 = st.columns(3)
    with col_t1:
        t_min = st.number_input("T Mínimo", value=-10.0)
    with col_t2:
        t_max = st.number_input("T Máximo", value=10.0)
    with col_t3:
        points = st.number_input("Resolução (pontos)", value=500, min_value=50, max_value=5000)
        
    if st.session_state.signals:
        signals_to_plot = st.multiselect("Selecione os sinais para plotar:", 
                                         list(st.session_state.signals.keys()), 
                                         default=list(st.session_state.signals.keys()))
        
        plot_dict = {name: st.session_state.signals[name] for name in signals_to_plot}
        
        if plot_dict:
            # We generate two arrays, one continuous and one discrete
            t_array_cont = np.linspace(t_min, t_max, int(points))
            t_array_disc = np.arange(np.floor(t_min), np.ceil(t_max) + 1)
            
            # Since plot_signals receives a single array, we will just use continuous array 
            # and for discrete we round it or pass both inside the function? 
            # Better to let plot_utils handle it or pass the appropriate array per signal.
            # We'll adjust plot_signals to evaluate using the correct array.
            
            # Re-implementing dynamic plot generation
            import plotly.graph_objects as go
            fig = go.Figure()
            colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2']
            c_idx = 0
            
            for name, sig in plot_dict.items():
                c = colors[c_idx % len(colors)]
                if sig.is_discrete:
                    y = sig.evaluate(t_array_disc)
                    if np.iscomplexobj(y): y = np.real(y)
                    fig.add_trace(go.Scatter(x=t_array_disc, y=y, mode='markers', marker=dict(size=8, color=c), name=name))
                    for tv, yv in zip(t_array_disc, y):
                        fig.add_shape(type="line", x0=tv, y0=0, x1=tv, y1=yv, line=dict(color=c, width=2))
                else:
                    y = sig.evaluate(t_array_cont)
                    if np.iscomplexobj(y): y = np.real(y)
                    fig.add_trace(go.Scatter(x=t_array_cont, y=y, mode='lines', line=dict(width=3, color=c), name=name))
                c_idx += 1
                
            fig.update_layout(
                xaxis_title="Tempo (t) / Amostra (n)", yaxis_title="Amplitude f(t) / x[n]",
                hovermode="x unified", legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(l=20, r=20, t=20, b=20), height=500
            )
            fig.add_hline(y=0, line_width=1, line_dash="dash", line_color="gray")
            fig.add_vline(x=0, line_width=1, line_dash="dash", line_color="gray")
            
            st.plotly_chart(fig, use_container_width=True)
            
        st.markdown("---")
        st.header("📐 Análise de Propriedades")
        
        # Tabs for each signal
        if signals_to_plot:
            tabs = st.tabs(signals_to_plot)
            for i, name in enumerate(signals_to_plot):
                with tabs[i]:
                    sig = st.session_state.signals[name]
                    st.latex(f"{name}({sig.var_name}) = {sig.get_latex()}")
                    
                    c1, c2, c3 = st.columns(3)
                    with c1:
                        st.subheader("Simetria")
                        is_ev = sig.is_even()
                        is_od = sig.is_odd()
                        if is_ev: st.success("Sinal PAR")
                        elif is_od: st.success("Sinal ÍMPAR")
                        else: st.warning("Nem Par, Nem Ímpar")
                        
                    with c2:
                        st.subheader("Energia")
                        # To prevent long UI blocking, we calculate energy in limits
                        # We'll use a button to trigger integral calculation
                        if st.button(f"Calcular Energia Total", key=f"en_{name}"):
                            with st.spinner("Integrando..."):
                                e = sig.energy()
                                if e is not None:
                                    st.info(f"E = {e}")
                                else:
                                    st.error("Não convergiu ou erro no cálculo.")
                                    
                    with c3:
                        st.subheader("Potência")
                        if st.button(f"Calcular Potência Média", key=f"pw_{name}"):
                            with st.spinner("Calculando Limites..."):
                                p = sig.power()
                                if p is not None:
                                    st.info(f"P = {p}")
                                else:
                                    st.error("Não convergiu ou erro no cálculo.")
    else:
        st.info("Adicione um sinal na barra lateral para visualizar seu gráfico e propriedades.")
