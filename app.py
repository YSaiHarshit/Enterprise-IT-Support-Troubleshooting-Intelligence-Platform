import streamlit as st
import requests
import html

st.set_page_config( page_title="Enterprise IT Support Intelligence",
                   page_icon="🛠️", layout="wide" , initial_sidebar_state="expanded")

API_URL = "http://127.0.0.1:8000"

HEALTH_API = f"{API_URL}/health"
KNOWLEDGE_API = f"{API_URL}/knowledge-base"
ASK_API = f"{API_URL}/ask"

st.markdown("""

<style>

.stApp {

  background-color: #f4f6fb;
}

.block-container {

    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {

   background: linear-gradient(135deg,#172554, #1e40af);
   padding:35px;
   border-radius:16px;
   color: white;
   margin-bottom: 28px;

}

.hero h1 {
    color: white !important;
    font-size: 30px;
    font-weight: 700;
    margin-bottom: 12px;
}

.hero p {
    color: #dbeafe !important;
    font-size: 16px;
    line-height: 1.0;
}

/* Dashboard headings */

.main h1,
.main h2,
.main h3,
.main h4 {
    color: #172650 !important;
}

.main h3 {
    margin-top: 0px !important;
    margin-bottom: 12px !important;
}

.custom-heading {
    margin-top: -34px !important;
    margin-bottom: 9px !important;
    color: #172650 !important;
}


/* Main content text */

.main p,
.main li,
.main label {
    color: #374151;
}

/* Metric cards */

.metric-card {
    background: white;
    padding: 22px 12px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    text-align: center;
    min-height: 115px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.metric-label {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 12px;
}

.metric-value {
    color: #1e3a8a;
    font-size: 22px;
    font-weight: 700;
    overflow-wrap: anywhere;
}

/* Suggested query buttons */

/* Suggested query buttons - default state */
.stButton button {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
    border: 1px solid #374151 !important;
    border-radius: 8px;
    min-height: 45px;
    font-weight: 500;
    transition: all 0.2s ease-in-out;
}

.stButton button:hover {
    background-color: #000000 !important;
    color: #FFFFFF !important;
    border: 1px solid #000000 !important;
}

.stButton button:hover p {
    color: #FFFFFF !important;
}


/* Chat messages */

div[data-testid="stChatMessage"] {
    border-radius: 12px;
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    color: #1f2937 !important;
}

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] span {
    color: #1f2937 !important;
}

/* Chat input */

.stChatInput textarea {
    color: white !important;
}

/* ===== FULL WIDTH CHATBOT CONTAINER ===== */

[data-testid="stBottom"] {
    width: 100% !important;
    left: 0 !important;
    right: 0 !important;
}

[data-testid="stBottom"] > div {
    max-width: 100% !important;
    width: 100% !important;
}

[data-testid="stBottomBlockContainer"] {
    max-width: 100% !important;
    width: 100% !important;
    padding-left: 6% !important;
    padding-right: 6% !important;
}

.stChatInputContainer {
    width: 100% !important;
    max-width: 100% !important;
}

[data-testid="stChatInput"] {
    width: 100% !important;
    max-width: 100% !important;
}

.stChatInput textarea {
    color: white !important;
}

/* Spinner color */
.stSpinner > div {
    color: #3B82F6 !important;
}

/* Spinner color */
[data-testid="stSpinner"] svg {
    color: #00C896 !important;
    stroke: #00C896 !important;
}


/* Remove chatbot bottom background */
[data-testid="stBottom"] {
    background: transparent !important;
    box-shadow: none !important;
    border: none !important;
}

[data-testid="stBottom"] > div {
    background: transparent !important;
    box-shadow: none !important;
}

[data-testid="stBottomBlockContainer"] {
    background: transparent !important;
}

/* Source box */

.source-box {
    background: #f8fafc;
    padding: 14px;
    border-radius: 8px;
    border-left: 4px solid #2563eb;
    margin-bottom: 10px;
    color: #1f2937;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #262730 !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] h4 {
    color: #ffffff !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] li {
    color: #ffffff;
}

section[data-testid="stSidebar"] .stMarkdown {
    color: #ffffff;
}


/* ===== SIDEBAR BACKGROUND ===== */

/* ===== SIDEBAR HEADINGS AND TEXT ===== */

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] h4,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* ===== SIDEBAR BUTTONS ===== */

section[data-testid="stSidebar"] .stButton button {
    background-color: #6045A5 !important;
    color: #FFFFFF !important;
    border: 1px solid #8068BC !important;
    border-radius: 9px;
    min-height: 48px;
    font-weight: 600 !important;
}

/* Button text */
section[data-testid="stSidebar"] .stButton button p,
section[data-testid="stSidebar"] .stButton button span {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Button hover */
section[data-testid="stSidebar"] .stButton button:hover {
    background-color: #087E8B !important;
    border-color: #087E8B !important;
}

/* ===== SIDEBAR FOOTER ===== */

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #E2DDF0 !important;
    opacity: 1 !important;
}


/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    padding: 15px;
    font-size: 14px;
}

</style>

""" , 
unsafe_allow_html=True
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_query" not in st.session_state:
    st.session_state.pending_query = None


def get_backend_status():

    try:

        response = requests.get( HEALTH_API , timeout=5 )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e :

        return {
            "status":"offline",
            "rag_loaded": False,
            "rag_error" : str(e)
        }

def get_knowledge_info():

    try:

        response = requests.get( KNOWLEDGE_API , timeout=5 )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException:

        return {}


backend_status = get_backend_status()

knowledge_info = get_knowledge_info()

with st.sidebar:

    st.markdown( "<h2 style='color:#2563eb;'>🛠️ IT Support Center</h2>",
                 unsafe_allow_html=True)

    st.caption("Enterprise Knowledge Intelligence")

    st.divider()

    st.subheader("Platform Status")

    status = backend_status.get("status")

    if status == "healthy":

        st.success("Backend Connected")
        st.success("Hybrid RAG Active")

    elif status == "degraded":

        st.warning("Backend Connected")
        st.error("RAG Not Initialized")

        st.caption("Check the FastAPI terminal for initialization errors.")

    else:

        st.error("Backend Offline")

        st.caption("Run: uvicorn backend.main:app --reload")

    st.divider()

    st.subheader("Retrieval Architecture")

    st.write("🔑 BM25 Keyword Search")

    st.write("🧠 Dense Vector Retrieval")

    st.write("🔗 Reciprocal Rank Fusion")

    st.write("🤖 OpenAI LLM")

    st.divider()

    st.subheader("Knowledge Categories")

    categories = [ "VPN Troubleshooting" , "Network Support" , "Outlook Support" , "Password Management" , "Software Installation" ]

    for category in categories:

        st.write(f"📄{category}")

    st.divider()

    if st.button( "🗑️ Clear Conversation", use_container_width=True ):

        st.session_state.messages = []

        st.session_state.pending_query = None

        st.rerun()

    if st.button( "🔄 Refresh Backend Status",use_container_width=True ):

        st.rerun()

    st.divider()

    st.caption("Enterprise IT Support Intelligence Platform")


st.html("""

<div class="hero">

    <h1> 🛠️ Enterprise IT Support & Troubleshooting Intelligence Platform </h1>

    <p>  AI-powered enterprise IT support using Hybrid Retrieval-Augmented Generation.
         Find relevant technical solutions through keyword and semantic search. </p>

</div>

    """
   )

# st.subheader("📊 Platform Overview")

# total_chunks = knowledge_info.get("total_chunks","N/A")

# retrieval_method = knowledge_info.get("retrieval_type","Hybrid RAG")

# keyword_engine = knowledge_info.get("keyword_engine","BM25")

# vector_engine = knowledge_info.get("semantic_engine","FAISS")

# metrics = [ ("Knowledge Chunks", total_chunks),("Retrieval Method", retrieval_method),
#             ("Keyword Engine", keyword_engine),("Vector Engine", vector_engine)  ]

# columns = st.columns(4)

# for col, (label,value) in zip(columns,metrics):
    
#     safe_label = html.escape(str(label))
    
#     safe_value = html.escape(str(value))
    
#     with col:
        
#         st.html(f"""

# <div class = "metric-card">

#    <div class="metric-label">
#       {safe_label}
#    </div>

#     <div class="metric-value">
#       {safe_value}
#     </div>

#  </div>

# """)

# st.write("")

st.markdown('<h3 class="custom-heading">Suggested IT Support Queries</h3>',
            unsafe_allow_html=True)


examples = [ "My company VPN is not connecting","Outlook is not syncing emails",
            "I forgot my corporate password","My laptop cannot access the internal network"]

example_cols = st.columns(4)

for index , example in enumerate(examples):

    with example_cols[index]:

        if st.button(example,key=f"example_{index}" , use_container_width=True ):

            st.session_state.pending_query = example

            st.rerun()


st.divider()

st.markdown( '<div id="chat-section"></div>', unsafe_allow_html=True)

st.markdown('<h3 class="custom-heading">💬 IT Support Assistant</h3>',
            unsafe_allow_html=True)

st.markdown(
    """
    <p style="
        margin-left: 15px;
        color: #374151;
        font-size: 16px;
        font-weight: 500;
        opacity: 1;
    ">
        Describe your IT issue. The system searches enterprise documentation and generates a solution.
    </p>
    """,
    unsafe_allow_html=True
)

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            sources = message.get("sources" , [] )

            if sources:

                with st.expander(f"📚 Retrieved Sources ({len(sources)})"):

                    for index,source in enumerate( sources , start = 1):

                        source_name = source.get("source","Knowledge Base")

                        content = source.get("content","")

                        st.markdown(f"**Source {index}:** `{source_name}`")

                        st.caption(content)

    
typed_query = st.chat_input("Describe your IT issue here...", width="stretch")

query = (st.session_state.pending_query
         if st.session_state.pending_query
         else typed_query
         )


if query:

    st.session_state.pending_query = None

    query = query.strip()

    if query:

        if not backend_status.get("rag_loaded"):

            st.error("Hybrid RAG is not initialized."
                     "Please check the FastAPI terminal")

        else:

            st.session_state.messages.append({

                "role":"user",
                "content": query

            })

            with st.spinner(" Searching enterprise knowledge base..."):

                try:

                    response = requests.post( ASK_API,
                                             json={
                                                 "query": query
                                             }, timeout=120 
                                             )

                    response.raise_for_status()

                    result = response.json()

                    answer = result.get("answer","No answer received.")

                    sources = result.get("sources",[])

                    st.session_state.messages.append({

                        "role":"assistant",
                        "content" : answer,
                        "sources": sources

                    })

                except requests.exceptions.ConnectionError:

                    st.session_state.messages.append({

                        "role": "assistant" ,
                        "content": (
                            "⚠️ Cannot connect to FastAPI. "
                            "Please start the backend server."
                        )

                    })

                except requests.exceptions.Timeout:

                    st.session_state.messages.append({

                        "role": "assistant",

                        "content": (
                            "⚠️ Request timed out. "
                            "Please try again." 
                        )

                    })

                except requests.exceptions.HTTPError:

                    try:

                        error_message = response.json().get("detail",
                                                            "Backend Request Failed")

                    except Exception:

                        error_message = "Backend Request Failed."

                    st.session_state.messages.append({

                        "role": "assistant",
                        "content": f"⚠️ {error_message}"

                    })

                except Exception as e:

                    st.session_state.messages.append({

                        "role":"assistant",
                        "content": f"⚠️ Unexpected error: {e}"

                    })

                st.rerun()


# st.divider()

# st.html("""

# <div class="footer">

#     <p> Enterprise IT Support & Troubleshooting Intelligence Platform </p>

#     <p>  Powered by Streamlit | FastAPI | Hybrid RAG </p>

# </div>

# """)
