import numpy as np  # Swapped JAX for NumPy
import plotly.graph_objects as go

# 1. 5D Data Generation (using NumPy)
t = np.linspace(0, 10, 1000)
x = t * np.cos(t)                
y = t * np.sin(t)                
z = t                             
intensity_w = np.sin(2 * t)      # Dim 4: Color
variance_v = np.abs(np.cos(t)) * 10  # Dim 5: Size

# 2. Visual Rendering
fig = go.Figure(data=[go.Scatter3d(
    x=x, y=y, z=z,
    mode='markers',
    marker=dict(
        size=variance_v,          
        color=intensity_w,        
        colorscale='Viridis',     
        colorbar=dict(title="Intensity (w)"),
        opacity=0.8
    )
)])

fig.update_layout(
    template="plotly_dark",
    title="ALPHA ALGEBRA | 5D Spectral-Manifold v1.1",
    scene=dict(xaxis_title='x', yaxis_title='y', zaxis_title='z')
)

# 3. Output
fig.write_html("index.html")
print("✨ 5D Manifold rendered to index.html using NumPy")
