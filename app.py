import streamlit as st
import asyncio
import pandas as pd
from datetime import datetime
from src.agent import MultiToolAgent
from src.schemas.agent_schemas import AgentRequest
from src.utils import get_memory_usage

try:
    from config.settings import settings
    MAX_MEMORY_MB = settings.MAX_MEMORY_MB
except ImportError:
    MAX_MEMORY_MB = 250

st.set_page_config(
    page_title="Multi-Tool Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🤖 Multi-Tool Agent Dashboard")
st.markdown("Orchestrate web search, database persistence, and email notifications with ease.")

@st.cache_resource
def get_agent():
    return MultiToolAgent(max_memory_mb=MAX_MEMORY_MB)

agent = get_agent()

col1, col2, col3 = st.columns(3)

with col1:
    workflow_type = st.selectbox(
        "Workflow Type",
        options=["Parallel", "Sequential"],
        help="Parallel: Execute tools simultaneously. Sequential: Execute tools in order."
    )

with col2:
    max_results = st.slider(
        "Search Results",
        min_value=1,
        max_value=10,
        value=5,
        help="Number of search results to retrieve"
    )

with col3:
    st.metric("Memory Usage", f"{get_memory_usage():.2f} MB")

st.divider()

col_search, col_email = st.columns(2)

with col_search:
    st.subheader("🔍 Search Configuration")
    search_query = st.text_input(
        "Search Query",
        value="Python asyncio concurrency",
        placeholder="Enter search query...",
        help="What would you like to search for?"
    )
    include_search = st.checkbox("Include Web Search", value=True)

with col_email:
    st.subheader("📧 Email Configuration (Optional)")
    include_email = st.checkbox("Send Email Notification", value=False)
    email_recipient = st.text_input(
        "Recipient Email",
        placeholder="user@example.com",
        help="Email address to receive notifications",
        disabled=not include_email
    )

st.divider()

st.subheader("⚙️ Execution Settings")
col_timeout, col_save = st.columns(2)

with col_timeout:
    timeout_sec = st.slider(
        "Timeout (seconds)",
        min_value=5,
        max_value=120,
        value=30,
        help="Maximum execution time"
    )

with col_save:
    save_to_db = st.checkbox("Save Results to Database", value=True)

st.divider()

async def run_workflow():
    tools = []
    tool_inputs = []

    if include_search:
        tools.append("web_search")
        tool_inputs.append({
            "query": search_query,
            "max_results": max_results
        })

    if include_email and email_recipient:
        if not agent.tools.get("email"):
            st.warning("⚠️ Email tool not configured. Set SMTP credentials in .env file.")
        else:
            tools.append("email")
            tool_inputs.append({
                "recipient": email_recipient,
                "subject": f"Multi-Tool Agent Results: {search_query}",
                "body": f"Workflow completed successfully at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            })

    if save_to_db and include_search:
        tools.append("database")
        tool_inputs.append({
            "operation": "insert",
            "table": "search_results",
            "data": {
                "query": search_query,
                "title": "Workflow Result",
                "link": "workflow://local",
                "body": f"Search executed in {workflow_type.lower()} mode"
            }
        })

    if not tools:
        st.error("❌ Please select at least one tool")
        return None

    request = AgentRequest(
        workflow_type=workflow_type.lower(),
        tools=tools,
        tool_inputs=tool_inputs,
        timeout_seconds=timeout_sec
    )

    return await agent.run_workflow(request)

if st.button("▶️ Execute Workflow", type="primary", use_container_width=True):
    with st.spinner("⏳ Executing workflow..."):
        try:
            response = asyncio.run(run_workflow())

            if response:
                st.success("✅ Workflow completed successfully!")

                col_status, col_time, col_memory = st.columns(3)

                with col_status:
                    status_emoji = "✅" if response.status == "success" else "⚠️"
                    st.metric("Status", f"{status_emoji} {response.status.upper()}")

                with col_time:
                    st.metric("Execution Time", f"{response.total_execution_time_ms:.2f} ms")

                with col_memory:
                    st.metric("Memory Delta", f"{response.memory_used_mb:.2f} MB")

                st.divider()

                st.subheader("📊 Tool Execution Details")
                results_data = []

                for result in response.results:
                    results_data.append({
                        "Tool": result.tool_name.replace("_", " ").title(),
                        "Status": "✅ Success" if result.status == "success" else "❌ Failed",
                        "Time (ms)": f"{result.execution_time_ms:.2f}",
                        "Details": result.error_message if result.status == "error" else "Completed"
                    })

                results_df = pd.DataFrame(results_data)
                st.dataframe(results_df, use_container_width=True, hide_index=True)

                if response.results and response.results[0].status == "success":
                    st.divider()
                    st.subheader("📝 Search Results")

                    search_result = response.results[0].result
                    if search_result and isinstance(search_result, dict):
                        results_items = search_result.get("results", [])

                        if results_items:
                            for idx, item in enumerate(results_items, 1):
                                with st.expander(f"Result {idx}: {item.get('title', 'N/A')[:60]}"):
                                    st.markdown(f"**Title:** {item.get('title', 'N/A')}")
                                    st.markdown(f"**URL:** {item.get('link', 'N/A')}")
                                    st.markdown(f"**Summary:** {item.get('body', 'N/A')}")
                        else:
                            st.info("ℹ️ No search results found")

                if save_to_db:
                    st.divider()
                    st.subheader("🗄️ Database Records")

                    try:
                        from src.schemas.agent_schemas import AgentRequest as DBRequest

                        db_request = DBRequest(
                            workflow_type="sequential",
                            tools=["database"],
                            tool_inputs=[{
                                "operation": "select",
                                "table": "search_results"
                            }]
                        )

                        db_response = asyncio.run(agent.run_workflow(db_request))

                        if db_response.results and db_response.results[0].status == "success":
                            rows = db_response.results[0].result.get("rows_returned", [])

                            if rows:
                                df = pd.DataFrame(rows)
                                st.dataframe(
                                    df[["id", "query", "title", "created_at"]],
                                    use_container_width=True,
                                    hide_index=True
                                )
                            else:
                                st.info("ℹ️ No records in database yet")
                    except Exception as e:
                        st.warning(f"⚠️ Could not retrieve database records: {str(e)}")

        except Exception as e:
            st.error(f"❌ Workflow failed: {str(e)}")

st.divider()

with st.sidebar:
    st.sidebar.header("ℹ️ About")
    st.sidebar.markdown("""
    **Multi-Tool Agent** orchestrates:
    - 🔍 Web Search (DuckDuckGo)
    - 🗄️ Database Persistence (SQLite)
    - 📧 Email Notifications (SMTP)

    **Features:**
    - Parallel & Sequential execution
    - Memory-optimized (<60MB)
    - Real-time monitoring
    - Pydantic v2 validation
    """)

    st.sidebar.divider()

    st.sidebar.header("⚙️ Configuration")

    if st.sidebar.checkbox("Show Advanced Settings"):
        st.sidebar.markdown("**Database Path:** `data/agent.db`")
        st.sidebar.markdown("**Max Memory:** `60 MB`")
        st.sidebar.markdown("**Cache:** Enabled (Agent instance)")

    st.sidebar.divider()

    if st.sidebar.button("🧹 Clear Session"):
        st.cache_resource.clear()
        st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    **Need help?**
    - Check README.md for documentation
    - View source: `src/agent.py`
    - Run tests: `pytest tests/ -v`
    """)
