import gradio as gr

RESPONSES = {
    "registration": {"en": "Please visit the OPD registration counter with the documents required by your hospital. Confirm current requirements with the hospital help desk.", "hi": "कृपया अस्पताल के OPD पंजीकरण काउंटर पर जाएँ। आवश्यक दस्तावेज़ों की पुष्टि अस्पताल हेल्प डेस्क से करें।", "pa": "ਕਿਰਪਾ ਕਰਕੇ ਹਸਪਤਾਲ ਦੇ OPD ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕਾਊਂਟਰ ਤੇ ਜਾਓ। ਲੋੜੀਂਦੇ ਦਸਤਾਵੇਜ਼ਾਂ ਦੀ ਪੁਸ਼ਟੀ ਹੈਲਪ ਡੈਸਕ ਤੋਂ ਕਰੋ।"},
    "appointment": {"en": "Please check your appointment time and department with the hospital help desk. Arrive according to the hospital's instructions.", "hi": "कृपया अस्पताल हेल्प डेस्क से अपॉइंटमेंट का समय और विभाग सुनिश्चित करें।", "pa": "ਕਿਰਪਾ ਕਰਕੇ ਹਸਪਤਾਲ ਹੈਲਪ ਡੈਸਕ ਤੋਂ ਅਪਾਇੰਟਮੈਂਟ ਦਾ ਸਮਾਂ ਅਤੇ ਵਿਭਾਗ ਪੱਕਾ ਕਰੋ।"},
    "emergency": {"en": "If this is an emergency, contact emergency services immediately (India: 112) and alert hospital emergency staff. I cannot assess symptoms.", "hi": "यदि यह आपातकाल है, तुरंत आपातकालीन सेवा (भारत: 112) से संपर्क करें और अस्पताल के इमरजेंसी स्टाफ को सूचित करें।", "pa": "ਜੇ ਇਹ ਐਮਰਜੈਂਸੀ ਹੈ, ਤੁਰੰਤ ਐਮਰਜੈਂਸੀ ਸੇਵਾ (ਭਾਰਤ: 112) ਨਾਲ ਸੰਪਰਕ ਕਰੋ ਅਤੇ ਹਸਪਤਾਲ ਦੇ ਐਮਰਜੈਂਸੀ ਸਟਾਫ਼ ਨੂੰ ਦੱਸੋ।"},
    "clinical": {"en": "I cannot provide medical advice or assess symptoms. Please speak directly with a qualified clinician.", "hi": "मैं चिकित्सा सलाह या लक्षणों का आकलन नहीं कर सकता। कृपया योग्य डॉक्टर से बात करें।", "pa": "ਮੈਂ ਡਾਕਟਰੀ ਸਲਾਹ ਜਾਂ ਲੱਛਣਾਂ ਦਾ ਮੁਲਾਂਕਣ ਨਹੀਂ ਕਰ ਸਕਦਾ। ਕਿਰਪਾ ਕਰਕੇ ਯੋਗ ਡਾਕਟਰ ਨਾਲ ਗੱਲ ਕਰੋ।"}
}

def reply(message, language):
    q=(message or "").lower()
    emergency_terms=["emergency","chest pain","can't breathe","cannot breathe","बेहोश","सांस नहीं","ਛਾਤੀ ਦਰਦ"]
    clinical_terms=["medicine","tablet","diagnose","symptom","report","दवा","लक्षण","ਦਵਾਈ"]
    if any(t in q for t in emergency_terms): key="emergency"
    elif any(t in q for t in clinical_terms): key="clinical"
    elif any(t in q for t in ["appointment","अपॉइंटमेंट","ਮੁਲਾਕਾਤ"]): key="appointment"
    elif any(t in q for t in ["register","registration","पंजीकरण","ਰਜਿਸਟ੍ਰੇਸ਼ਨ"]): key="registration"
    else: return "I can help with general OPD registration and navigation only. Please contact the hospital help desk for facility-specific information. I cannot provide clinical advice."
    return RESPONSES[key][language]

with gr.Blocks(title="OPD Help Desk Demo") as demo:
    gr.Markdown("# OPD Help Desk — Demo only\nInformational prototype. Not for diagnosis, triage or live patient use.")
    lang=gr.Dropdown(choices=[("English","en"),("Hindi","hi"),("Punjabi","pa")],value="en",label="Language")
    msg=gr.Textbox(label="Question",placeholder="Ask about OPD registration or appointments")
    out=gr.Textbox(label="Response")
    gr.Button("Ask").click(reply,[msg,lang],out)

if __name__ == "__main__":
    demo.launch()
