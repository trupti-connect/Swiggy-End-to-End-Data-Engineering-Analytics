import streamlit as st
import pandas as pd
from groq import Groq
import plotly.express as px

st.set_page_config(page_title="Swiggy Multi-Data Assistant", layout="wide")
st.title("🍔 Swiggy Multi-Parquet Data Assistant & Visualizer")

# 1. API Key Input Section
st.sidebar.header("🔑 Authentication")
groq_api_key = st.sidebar.text_input("Enter your Groq API Key:", type="password")

# 2. File & Folder Upload Section 
st.header("📁 Upload Datasets")
# Setting accept_multiple_files=True allows selecting multiple files or dragging an entire folder
uploaded_files = st.file_uploader(
    "Upload multiple Parquet files or drag-and-drop a folder containing them", 
    type=["parquet"], 
    accept_multiple_files=True
)

# 3. Process Data if files are uploaded
if uploaded_files:
    dataframes = {}
    
    # Load all uploaded files into a dictionary mapping filename -> DataFrame
    for file in uploaded_files:
        try:
            # Clean up name to use as a table reference (e.g., removing extensions)
            table_name = file.name.split(".")[0]
            dataframes[table_name] = pd.read_parquet(file)
        except Exception as file_err:
            st.error(f"Error reading file {file.name}: {file_err}")

    if dataframes:
        st.success(f"Successfully loaded {len(dataframes)} table(s): {', '.join(dataframes.keys())}")
        
        # Create Tabs for neat organization
        tab1, tab2 = st.tabs(["💬 Chat with Agent", "📊 Visual Insights"])
        
        # -------------------------------------------------------------
        # TAB 1: AI Chat Agent (Multi-Table Aware)
        # -------------------------------------------------------------
        with tab1:
            st.write("### 🔍 Dataset Overviews")
            
            # Generate a combined summary context for the AI agent
            combined_context = ""
            
            # Display mini previews of all tables dynamically
            for t_name, df in dataframes.items():
                with st.expander(f"📋 Table: {t_name} ({len(df)} rows, {len(df.columns)} columns)"):
                    st.dataframe(df.head(3), use_container_width=True)
                
                # Append each table's schema/sample to the AI context string
                combined_context += f"\n--- Table Name: {t_name} ---\n"
                combined_context += f"Columns: {list(df.columns)}\n"
                combined_context += f"Data Sample:\n{df.head(5).to_string()}\n"

            st.header("🤖 Ask the Agent")
            st.info("The agent can see metadata and previews for ALL uploaded tables above.")
            user_question = st.text_input("What would you like to know about these datasets?")

            if user_question:
                if not groq_api_key:
                    st.error("Please enter your Groq API key in the sidebar to talk to the agent.")
                else:
                    with st.spinner("Groq agent is analyzing your tables..."):
                        try:
                            client = Groq(api_key=groq_api_key)

                            response = client.chat.completions.create(
                                model="openai/gpt-oss-120b",
                                messages=[
                                    {
                                        "role": "system", 
                                        "content": f"You are a helpful data analyst. Here is schema info and data previews for the user's uploaded tables:\n{combined_context}"
                                    },
                                    {"role": "user", "content": user_question}
                                ]
                            )
                            st.markdown("### 📝 Answer:")
                            st.write(response.choices[0].message.content)
                        except Exception as ai_err:
                            st.error(f"AI Agent error: {ai_err}")

        # -------------------------------------------------------------
        # TAB 2: Visual Insights
        # -------------------------------------------------------------
        with tab2:
            st.header("📈 Dynamic Chart Generator")
            
            # 1. Step one: choose WHICH loaded table to chart
            selected_table = st.selectbox("Select Table to Visualize:", list(dataframes.keys()))
            active_df = dataframes[selected_table]
            
            # Extract column options for the selected dataframe
            all_columns = active_df.columns.tolist()
            numeric_columns = active_df.select_dtypes(include=['number']).columns.tolist()
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                chart_type = st.selectbox("Choose Chart Type:", ["Bar Chart", "Line Chart", "Scatter Plot", "Pie Chart"])
            with col2:
                x_axis = st.selectbox("Select X-Axis Data:", all_columns)
            with col3:
                default_y = numeric_columns[0] if numeric_columns else all_columns[0]
                y_axis = st.selectbox("Select Y-Axis Data:", all_columns, index=all_columns.index(default_y))
            
            st.write("---")
            
            # Render chart dynamically on the active dataframe
            try:
                if chart_type == "Bar Chart":
                    fig = px.bar(active_df.head(100), x=x_axis, y=y_axis, title=f"[{selected_table}] {y_axis} by {x_axis} (Top 100 rows)", template="plotly_white")
                    st.plotly_chart(fig, use_container_width=True)
                    
                elif chart_type == "Line Chart":
                    fig = px.line(active_df.head(100), x=x_axis, y=y_axis, title=f"[{selected_table}] {y_axis} trend over {x_axis} (Top 100 rows)", template="plotly_white")
                    st.plotly_chart(fig, use_container_width=True)
                    
                elif chart_type == "Scatter Plot":
                    fig = px.scatter(active_df, x=x_axis, y=y_axis, title=f"[{selected_table}] Scatter Distribution of {x_axis} vs {y_axis}", template="plotly_white")
                    st.plotly_chart(fig, use_container_width=True)
                    
                elif chart_type == "Pie Chart":
                    fig = px.pie(active_df.head(50), names=x_axis, values=y_axis, title=f"[{selected_table}] Proportion share of {x_axis} (Top 50 rows)")
                    st.plotly_chart(fig, use_container_width=True)
                    
            except Exception as chart_err:
                st.error(f"Cannot draw chart: {chart_err}. Try pairing text columns with numeric columns.")

else:
    st.warning("Please upload one or more Parquet files (or a full data folder) to begin.")