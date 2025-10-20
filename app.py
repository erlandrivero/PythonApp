import streamlit as st
import os
from together import Together
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Python Code Generator",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTextArea textarea {
        font-family: 'Courier New', monospace;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Together AI client
@st.cache_resource
def get_together_client():
    """Initialize and cache the Together AI client"""
    api_key = os.environ.get("TOGETHER_API_KEY")
    if not api_key:
        st.error("⚠️ TOGETHER_API_KEY not found in environment variables!")
        st.stop()
    return Together(api_key=api_key)

def generate_code(client, prompt, model="meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo", max_tokens=2000, temperature=0.7):
    """
    Generate Python code using Together AI
    
    Args:
        client: Together AI client instance
        prompt: User's code description
        model: Model to use for generation
        max_tokens: Maximum tokens in response
        temperature: Sampling temperature
    
    Returns:
        Generated code as string
    """
    try:
        system_message = """You are an expert Python programmer. Generate clean, well-documented, 
        and efficient Python code based on user requirements. Include:
        - Proper docstrings
        - Type hints where appropriate
        - Error handling
        - Comments explaining complex logic
        - Example usage if applicable
        
        Only return the Python code without additional explanations unless specifically requested."""
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": f"Write Python code for: {prompt}"}
            ],
            max_tokens=max_tokens,
            temperature=temperature,
            top_p=0.9,
            top_k=50,
            repetition_penalty=1.1,
            stop=["<|eot_id|>", "<|eom_id|>"]
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        st.error(f"Error generating code: {str(e)}")
        return None

def main():
    """Main application function"""
    
    # Header
    st.title("🐍 Python Code Generator")
    st.markdown("### Powered by Together AI")
    st.markdown("---")
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Model selection
        model_options = {
            "Llama 3.1 8B (Fast)": "meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
            "Llama 3.1 70B (Powerful)": "meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
            "CodeLlama 34B": "codellama/CodeLlama-34b-Instruct-hf",
            "Mixtral 8x7B": "mistralai/Mixtral-8x7B-Instruct-v0.1"
        }
        
        selected_model_name = st.selectbox(
            "Select Model",
            options=list(model_options.keys()),
            index=0
        )
        selected_model = model_options[selected_model_name]
        
        # Advanced settings
        with st.expander("Advanced Settings"):
            max_tokens = st.slider("Max Tokens", 500, 4000, 2000, 100)
            temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
        
        st.markdown("---")
        
        # Example prompts
        st.header("💡 Example Prompts")
        example_prompts = [
            "Write a function to reverse a string",
            "Create a class for a binary search tree with insert and search methods",
            "Write a script to read a CSV file and calculate statistics",
            "Create a decorator for timing function execution",
            "Write a function to validate email addresses using regex",
            "Create a simple REST API using Flask",
            "Write a function to find the longest palindrome in a string",
            "Create a class for managing a database connection pool"
        ]
        
        for i, example in enumerate(example_prompts):
            if st.button(f"📝 {example[:40]}...", key=f"example_{i}"):
                st.session_state.prompt = example
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Describe Your Code")
        
        # Initialize session state for prompt
        if 'prompt' not in st.session_state:
            st.session_state.prompt = ""
        
        user_prompt = st.text_area(
            "What Python code would you like to generate?",
            value=st.session_state.prompt,
            height=200,
            placeholder="Example: Write a function to calculate the Fibonacci sequence up to n terms",
            key="user_input"
        )
        
        # Generate button
        generate_button = st.button("🚀 Generate Code", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("✨ Generated Code")
        
        if generate_button and user_prompt.strip():
            with st.spinner("🔄 Generating code..."):
                client = get_together_client()
                generated_code = generate_code(
                    client, 
                    user_prompt, 
                    model=selected_model,
                    max_tokens=max_tokens,
                    temperature=temperature
                )
                
                if generated_code:
                    # Store in session state
                    st.session_state.generated_code = generated_code
                    st.session_state.last_prompt = user_prompt
                    
                    st.success("✅ Code generated successfully!")
        
        # Display generated code
        if 'generated_code' in st.session_state:
            st.code(st.session_state.generated_code, language="python", line_numbers=True)
            
            # Download button
            st.download_button(
                label="📥 Download Code",
                data=st.session_state.generated_code,
                file_name="generated_code.py",
                mime="text/x-python",
                use_container_width=True
            )
            
            # Show prompt used
            with st.expander("View Original Prompt"):
                st.info(st.session_state.last_prompt)
        else:
            st.info("👈 Enter a description and click 'Generate Code' to get started!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666;'>
            <p>Built with Streamlit and Together AI | 
            <a href='https://github.com' target='_blank'>GitHub</a> | 
            <a href='https://docs.together.ai' target='_blank'>Together AI Docs</a></p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
