import streamlit as st
import pandas as pd
import os
from google import genai
from dotenv import load_dotenv
import urllib.parse

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Life-OS Wellbeing Dashboard", page_icon="🧘", layout="wide")

# Custom UI for SaaS look
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .metric-value {
        font-size: 2rem !important;
        font-weight: bold;
        color: #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

# Main Title
st.title("🧘 Life-OS: Digital Wellbeing & Coaching Dashboard")
st.markdown("Track your screen time, fight digital addiction, and reclaim your time with AI-powered coaching.")

# Initialize Gemini Client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("Missing Gemini API Key. Please add it to your .env file or Streamlit Secrets.")

# Load Data
@st.cache_data
def load_data():
    if not os.path.exists("screentime.csv"):
        return pd.DataFrame()
    return pd.read_csv("screentime.csv")

df = load_data()

if df.empty:
    st.warning("No screen time data found. Please ensure screentime.csv exists.")
    st.stop()

# Ensure Date column is string for easier filtering
df['Date'] = df['Date'].astype(str)

# Sidebar Controls
st.sidebar.header("🎯 Dashboard Controls")
available_dates = sorted(df['Date'].unique())
selected_date = st.sidebar.selectbox("Select a Day to Analyze", available_dates)

daily_goal_hours = st.sidebar.slider("Daily Screen Time Goal (Hours)", min_value=1, max_value=12, value=4)
daily_goal_mins = daily_goal_hours * 60

# Filter Data for Selected Day
day_df = df[df['Date'] == selected_date]

# --- KPI ROW ---
st.subheader(f"📊 Daily Overview: {selected_date}")

# Calculate metrics
total_mins_today = int(day_df['Minutes_Used'].sum())
total_hours_today = total_mins_today / 60

# Find most used app
if not day_df.empty:
    app_usage = day_df.groupby('App_Name')['Minutes_Used'].sum()
    most_used_app = app_usage.idxmax()
    most_used_app_mins = app_usage.max()
else:
    most_used_app = "No data"
    most_used_app_mins = 0

# Delta logic
delta_mins = total_mins_today - daily_goal_mins 
# If total > goal, delta is positive. with delta_color="inverse", positive is RED (bad), negative is GREEN (good).
if delta_mins > 0:
    delta_str = f"+{delta_mins} mins over goal"
elif delta_mins < 0:
    delta_str = f"{abs(delta_mins)} mins under goal"
else:
    delta_str = "Met exact goal"

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Total Screen Time", value=f"{total_hours_today:.1f} hrs", delta=delta_str, delta_color="inverse")

with col2:
    st.metric(label="Most Used App", value=most_used_app, delta=f"{int(most_used_app_mins)} mins", delta_color="off")

with col3:
    st.metric(label="Daily Goal", value=f"{daily_goal_hours} hrs")


# --- VISUALIZATIONS ---
st.markdown("---")
st.subheader("📈 14-Day Trend")
trend_col1, trend_col2 = st.columns([2, 1])

with trend_col1:
    # Trend over the last 14 days
    trend_df = df.groupby('Date')['Minutes_Used'].sum().reset_index()
    # Convert minutes to hours for better readability on chart
    trend_df['Hours_Used'] = trend_df['Minutes_Used'] / 60
    st.bar_chart(data=trend_df, x='Date', y='Hours_Used', use_container_width=True)

with trend_col2:
    # Category breakdown for selected day
    if not day_df.empty:
        cat_df = day_df.groupby('Category')['Minutes_Used'].sum().reset_index()
        cat_df['Hours_Used'] = cat_df['Minutes_Used'] / 60
        # Streamlit bar_chart won't easily map color to category, but this is simple and clean
        st.write(f"**Category Breakdown ({selected_date})**")
        st.dataframe(cat_df[['Category', 'Hours_Used']].style.format({'Hours_Used': '{:.1f}'}), use_container_width=True, hide_index=True)


# --- AI INTEGRATION & INNOVATION ---
st.markdown("---")
st.subheader("🧠 Brutal-but-Fair AI Coaching")

if st.button("Generate Today's Actionable Intelligence"):
    if not api_key:
        st.error("Please configure your Gemini API key first.")
    else:
        with st.spinner("Analyzing your digital habits..."):
            try:
                # 8. Data Bridge
                aggregated_data = day_df.groupby('Category')['Minutes_Used'].sum().to_dict()
                data_string = f"Date: {selected_date}\nTotal Minutes: {total_mins_today}\nCategory Breakdown:\n"
                for cat, m in aggregated_data.items():
                    data_string += f"- {cat}: {m} minutes\n"
                    
                # 9. System Prompt
                prompt = f"""
                You are a holistic, brutal-but-fair productivity and lifestyle coach.
                Review the following digital screen time data for your client.
                
                Data:
                {data_string}
                
                Your Task:
                1. Give a brutal-but-fair assessment of their screen time today. Don't be afraid to be strict if they spent hours on social media or entertainment, but encourage them if they spent time coding/educating.
                2. IMPORTANT: Do not just say "use your phone less". Suggest HIGHLY SPECIFIC physical, real-world replacements tailored to the categories they overused.
                3. Keep your advice concise, structured with bullet points, and impactful.
                """
                
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemma-4-26b-a4b-it',
                    contents=prompt
                )
                
                # 10. The Output
                if total_mins_today > daily_goal_mins:
                    st.warning("⚠️ Action Required: Screen Time Exceeded")
                    st.markdown(response.text)
                else:
                    st.info("✅ Great Job: Screen Time Within Goal")
                    st.markdown(response.text)
                    
                # 11. Innovation Deliverable: The Guilt-Trip Avatar (Pollinations)
                st.subheader("🎨 Your Digital Mirror")
                if total_mins_today > daily_goal_mins:
                    st.write("Based on today's habits, this is your current trajectory:")
                    img_prompt = "a lazy zombie slumping and staring mindlessly at a glowing smartphone in a dark messy room cinematic lighting"
                else:
                    st.write("Based on today's habits, this is your current trajectory:")
                    img_prompt = "a focused futuristic warrior meditating peacefully in a bright clean nature filled environment cinematic lighting"
                    
                encoded_prompt = urllib.parse.quote(img_prompt)
                pollinations_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=800&height=400&nologo=true"
                st.image(pollinations_url, caption="Your AI-Generated Persona for the Day", use_container_width=True)
                
            except Exception as e:
                error_str = str(e)
                if "429" in error_str:
                    st.error("⏳ API Rate Limit (Limit: 0) Detected. Falling back to Local Mock Mode for UI Demonstration...")
                    
                    # Mock Fallback so they can still present the capstone
                    mock_response = "**Local Coaching Diagnostic:**\n\n- **Warning:** I noticed a heavy reliance on your devices today.\n- **Recommendation 1 (Physical):** Instead of scrolling, take a 15-minute walk outside without your phone. It resets your dopamine baselines.\n- **Recommendation 2 (Environment):** Put your phone in another room while working to naturally decrease usage."
                    
                    if total_mins_today > daily_goal_mins:
                        st.warning("⚠️ Action Required: Screen Time Exceeded")
                        st.markdown(mock_response)
                        st.subheader("🎨 Your Digital Mirror")
                        st.write("Based on today's habits, this is your current trajectory:")
                        img_prompt = "a lazy zombie slumping and staring mindlessly at a glowing smartphone in a dark messy room cinematic lighting"
                    else:
                        st.info("✅ Great Job: Screen Time Within Goal")
                        st.markdown(mock_response)
                        st.subheader("🎨 Your Digital Mirror")
                        st.write("Based on today's habits, this is your current trajectory:")
                        img_prompt = "a focused futuristic warrior meditating peacefully in a bright clean nature filled environment cinematic lighting"
                        
                    import urllib.parse
                    encoded_prompt = urllib.parse.quote(img_prompt)
                    pollinations_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=800&height=400&nologo=true"
                    st.image(pollinations_url, caption="Your AI-Generated Persona for the Day", use_container_width=True)

                else:    
                    st.error(f"Error communicating with AI: {error_str}")
