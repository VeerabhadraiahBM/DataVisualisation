import numpy as np
import pandas as pd
import plotly.graph_objects as go

# 1. Load GPS Dataset
gps_df = pd.read_csv('drone_gps_no_timestamp.csv')

# 2. Origin Reference Constants
lat_0, lon_0, alt_0 = 37.7749, -122.4194, 10.0  
R_e = 6378137.0  # Earth radius in meters
lat_0_rad = np.radians(lat_0)

# 3. Transform GPS to Local Cartesian Coordinates (ENU)
gps_x = R_e * np.radians(gps_df['longitude'] - lon_0) * np.cos(lat_0_rad)
gps_y = R_e * np.radians(gps_df['latitude'] - lat_0)
gps_z = gps_df['altitude'] - alt_0

# 4. Build Plotly Figure
fig = go.Figure()

# Drone GPS Track (Blue line, dot markers)
fig.add_trace(go.Scatter3d(
    x=gps_x, y=gps_y, z=gps_z, mode='lines+markers',
    name='Drone GPS Track',
    marker=dict(size=3, color='#0033cc'),
    line=dict(color='#0033cc', width=2),
    hovertext=[f"Alt: {alt:.1f}m" for alt in gps_df['altitude']]
))

# Layout Styling
fig.update_layout(
    title=dict(text='3D Trajectory: Drone GPS Track', x=0.5, y=0.95),
    scene=dict(
        xaxis=dict(title='East (meters)', backgroundcolor="white", gridcolor="lightgray", showbackground=True),
        yaxis=dict(title='North (meters)', backgroundcolor="white", gridcolor="lightgray", showbackground=True),
        zaxis=dict(title='Up (meters)', backgroundcolor="white", gridcolor="lightgray", showbackground=True),
        aspectmode='data'
    ),
    paper_bgcolor='white',
    plot_bgcolor='white',
    margin=dict(l=0, r=0, b=0, t=50),
    legend=dict(yanchor="top", y=0.95, xanchor="right", x=0.95)
)

fig.show()