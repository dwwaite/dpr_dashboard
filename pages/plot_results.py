import polars as pl
import streamlit as st
import plotly.graph_objects as go
from plotly.colors import qualitative as plt_colours

from pages.sidebar import render_sidebar
from lib.utilities import validate_session_state

st.set_page_config(
    page_title='DPR Simulator',
    page_icon=':material/chart_data:',
)
validate_session_state(['colour_map'])
render_sidebar()

st.markdown('# Plot Results')

if len(st.session_state.simulations) > 0:
    selected_simulation = st.pills(
        'Select data',
        st.session_state.simulations,
        format_func=lambda x: x.label,
        selection_mode='single',
    )

    tab1, tab2, tab3 = st.tabs(['Hit rate by AC', 'Damage by AC', 'Damage by Label'])

    with tab1:
        if selected_simulation:

            df = (
                selected_simulation
                .data
                .group_by(['Label', 'Target_AC'])
                .agg(
                    pl.col('Number_hits').sum() / pl.col('Number_hits').count(),
                    pl.col('Number_crits').sum() / pl.col('Number_crits').count(),
                )
                .with_columns(
                    Number_hits=pl.col('Number_hits') - pl.col('Number_crits')
                )
            )

            plot_labels = (
                df
                .get_column('Label')
                .unique()
                .sort(descending=False)
            )

            for label, colour in zip(plot_labels, plt_colours.Plotly):
                if label not in st.session_state.colour_map:
                    st.session_state.colour_map[label] = colour

            #for label in plot_labels:
            #    with st.popover(label):
            #        st.session_state.colour_map[label] = st.color_picker(
            #            label,
            #            key=f"colour_{label}",
            #            value=st.session_state.colour_map.get(label),
            #        )

            #    st.session_state.colour_map[label] = st.session_state[f"colour_{label}"]

            fig = go.Figure()

            for label in plot_labels:
                label_df = df.filter(pl.col('Label') == label)
                colour = st.session_state.colour_map[label]

                fig.add_trace(go.Bar(
                    x=label_df['Target_AC'],
                    y=label_df['Number_hits'],
                    name='Regular',
                    legendgroup=label,
                    legendgrouptitle_text=label,
                    offsetgroup=label,
                    marker_color=colour,
                ))

                fig.add_trace(go.Bar(
                    x=label_df['Target_AC'],
                    y=label_df['Number_crits'],
                    name='Critical',
                    legendgroup=label,
                    legendgrouptitle_text=label,
                    offsetgroup=label,
                    marker_color=colour,
                    opacity=0.5,
                ))

            fig.update_layout(
                barmode='stack',
                xaxis_title='Target AC value',
                yaxis_title='Number of successes',
                legend=dict(
                    traceorder='grouped',
                    groupclick='togglegroup',
                ),
            )

            plot_space = st.empty()

            with plot_space:
                st.plotly_chart(fig)
