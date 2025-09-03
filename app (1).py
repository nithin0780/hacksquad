from streamlit import st
from coach.ibm_model import IBMModel
from utils.emotion_analysis import analyze_emotion

def main():
    st.title("AI-Driven Contextual Financial Coach")
    
    user_input = st.text_area("Enter your financial question or situation:")
    
    if st.button("Get Advice"):
        if user_input:
            # Analyze the emotional context of the user input
            try:
                emotion = analyze_emotion(user_input)
                st.write(f"Emotional Context: {emotion}")
            except Exception as e:
                st.error(f"Emotion analysis error: {e}")
                return
            
            # Load the IBM model and make a prediction
            try:
                model = IBMModel()
                model.load_model()
                prediction = model.predict(user_input)
                st.write("Advice from your financial coach:")
                st.write(prediction)
            except Exception as e:
                st.error(f"Model error: {e}")
        else:
            st.warning("Please enter a question or situation.")

if __name__ == "__main__":
    main()