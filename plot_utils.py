import plotly.graph_objects as go
import numpy as np

def plot_signals(signals_dict, t_array, title="Gráfico de Sinais"):
    """
    Plots a dictionary of signals. 
    signals_dict: { "Nome do Sinal": SignalCore_object }
    t_array: numpy array of time/domain
    """
    fig = go.Figure()
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2']
    color_idx = 0
    
    for name, signal in signals_dict.items():
        y_array = signal.evaluate(t_array)
        
        # Handle complex outputs if any (SymPy lambdify might yield complex for roots of negative numbers)
        if np.iscomplexobj(y_array):
            y_array = np.real(y_array)
            
        color = colors[color_idx % len(colors)]
        
        if signal.is_discrete:
            # Stem plot for discrete
            fig.add_trace(go.Scatter(
                x=t_array,
                y=y_array,
                mode='markers',
                marker=dict(size=8, color=color),
                name=name
            ))
            # Add vertical lines for stem
            for t_val, y_val in zip(t_array, y_array):
                fig.add_shape(
                    type="line",
                    x0=t_val, y0=0, x1=t_val, y1=y_val,
                    line=dict(color=color, width=2)
                )
        else:
            # Line plot for continuous
            fig.add_trace(go.Scatter(
                x=t_array,
                y=y_array,
                mode='lines',
                line=dict(width=3, color=color),
                name=name
            ))
            
        color_idx += 1

    fig.update_layout(
        title=title,
        xaxis_title="Tempo (t) / Amostra (n)",
        yaxis_title="Amplitude f(t) / x[n]",
        template="plotly_dark", # default dark mode
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        margin=dict(l=20, r=20, t=60, b=20)
    )
    
    # Add a horizontal line at y=0
    fig.add_hline(y=0, line_width=1, line_dash="dash", line_color="gray")
    # Add a vertical line at x=0
    fig.add_vline(x=0, line_width=1, line_dash="dash", line_color="gray")
    
    return fig
