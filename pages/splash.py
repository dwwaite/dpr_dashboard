import streamlit as st

def render_splash():
    
    st.markdown('# Get started!')
    st.markdown(
        """
        <style>
        .block-container {
            max-width: 1200px;
            margin: auto;
        }

        /* Remove Streamlit default button appearance */
        div.stButton > button {
            all: unset;

            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;

            height: 220px;
            aspect-ratio: 1 / 1;

            border-radius: 16px;
            border: 1px solid #ddd;
            background-color: var(--st-background-color);

            padding: 20px;
            gap: 8px;

            cursor: pointer;

            transition: all 0.2s ease;
        }

        /* Hover */
        div.stButton > button:hover {
            filter: brightness(1.1);
            transform: translateY(-4px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.3);
        }

        /* Remove inner dark block issue */
        div.stButton > button > div {
            width: 100%;
        }

        /* ICON (first line inside paragraph) */
        div.stButton > button p {
            margin: 0;
        }

        /* Make first line (icon) big */
        div.stButton > button p:first-child {
            font-size: 40px;
        }

        /* Title (bold markdown becomes <strong>) */
        div.stButton > button strong {
            font-size: 18px;
            color: var(--st-primary-color);
            display: block;
            margin-top: 6px;
        }

        /* Subtitle = remaining text */
        div.stButton > button p:last-child {
            font-size: 13px;
            color: var(--st-text-color);
            margin-top: 4px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )

    cards = [
        ('🧬', 'Run simulator', 'Run and save a new simulation', 'pages/run_simulator.py'),
        ('📔', 'Data manipulation', 'Modify and reorder a data table', 'pages/data_manipulator.py'),
        ('📈', 'Visualise results', 'Plot and compare one or more data sets', 'pages/plot_results.py'),
    ]

    n_columns = 3
    columns = st.columns(n_columns)

    for i, (icon, title, desc, page) in enumerate(cards):
        current_col = columns[i % n_columns]

        with current_col:
            label = f"**{icon} {title}**\n{desc}"

            if st.button(label, use_container_width=True):
                st.switch_page(page)
