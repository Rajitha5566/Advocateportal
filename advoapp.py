import streamlit as st
import pandas as pd
import time
import smtplib
from email.message import EmailMessage
from streamlit_option_menu import option_menu
from db import save_appointment, save_enquiry, get_appointments, get_enquiries


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Advocate Office Information Portal",
    page_icon="⚖️",
    layout="wide"
)


# ---------------- COMMON DETAILS ----------------
PHONE = "9502788916"
EMAIL = "maheshpeddargalla2000@gmail.com"
ENROLLMENT_NO = "2627"

WHATSAPP_LINK = "https://wa.me/919502788916"
CALL_LINK = "tel:9502788916"
EMAIL_LINK = f"mailto:{EMAIL}"


# ---------------- LANGUAGE TEXT ----------------
TEXT = {
    "English": {
        "advocate_name": "Peddargalla Mahesh",
        "education_value": "B.A. LL.B",
        "address_value": "Attapur, Hyderabad, Telangana",
        "bar_council_value": "Bar Council of Telangana",
        "court_info_value": "Upperpally Rajendranagar Court, Chevella Court, Kukatpally Court",

        "disclaimer_title": "⚖️ Disclaimer",
        "disclaimer_1": "As per the rules of the Bar Council of India, advocates are not permitted to advertise or solicit work.",
        "disclaimer_2": "This website is only for general information about the advocate office. The information provided here should not be treated as legal advice.",
        "disclaimer_3": "By continuing, you confirm that you are accessing this website voluntarily for your own information. Use of this website does not create an advocate-client relationship.",
        "agree": "I Agree and Continue",

        "home": "Home",
        "about": "About",
        "practice_areas": "Practice Areas",
        "appointment": "Appointment",
        "enquiry": "Enquiry",
        "contact": "Contact",
        "admin": "Admin",

        "home_title": "Advocate Office Information Portal",
        "home_para": "A professional information portal providing general details about practice areas, office information, court location, and appointment request process.",
        "note": "Note",
        "home_note": "This website is not intended for advertisement, solicitation, or direct legal advice.",
        "office_info": "Office Information",

        "practice_card_title": "⚖️ Practice Areas",
        "practice_card_text": "General information related to civil, criminal, family, property, consumer, and legal documentation matters.",
        "appointment_card_title": "📅 Appointment Request",
        "appointment_card_text": "Visitors can submit a consultation request. The office may contact based on availability.",
        "court_card_title": "📍 Court Information",
        "court_card_text": "Office location, court location information, contact details, and appointment process.",

        "advocate": "Advocate",
        "registration": "Registration",
        "office_address": "Office Address",

        "about_title": "About the Advocate",
        "education": "Education",
        "bar_council": "Bar Council",
        "enrollment_number": "Enrollment Number",
        "office_location": "Office Location",
        "phone": "Phone",
        "email": "Email",
        "court_information": "Court Information",
        "about_text": "This section provides neutral professional information about the advocate, office location, registration details, and areas of legal practice.",

        "practice_title": "Practice Areas",
        "civil": "Civil Matters",
        "civil_text": "General information related to civil disputes, recovery matters, contracts, and civil remedies.",
        "family": "Family Matters",
        "family_text": "Information related to matrimonial issues, maintenance, and family-related matters.",
        "property": "Property Matters",
        "property_text": "Information related to property documents, title verification, disputes, and partition matters.",
        "criminal": "Criminal Matters",
        "criminal_text": "Information related to complaints, FIR process, bail, and criminal procedure.",
        "consumer": "Consumer Matters",
        "consumer_text": "Information related to consumer complaints, service issues, and defective products.",
        "legal_doc": "Legal Documentation",
        "legal_doc_text": "Information related to notices, agreements, affidavits, petitions, and drafting.",
        "general_awareness": "The information provided here is only for general awareness and should not be considered legal advice for any specific case.",

        "appointment_title": "Appointment Request",
        "appointment_note": "Submitting this form does not create an advocate-client relationship. The office may contact you based on availability.",
        "select_matter_type": "Select Matter Type",
        "full_name": "Full Name",
        "phone_number": "Phone Number",
        "email_address": "Email Address",
        "preferred_date": "Preferred Date",
        "brief_description": "Brief description of your matter",
        "submit_request": "Submit Request",
        "name_phone_error": "Please enter name and phone number.",
        "appointment_success": "Your appointment request has been saved successfully.",
        "email_sent": "Email notification sent to office.",
        "email_optional": "Email notification is optional and not configured yet.",

        "enquiry_title": "Enquiry Form",
        "enquiry_warning": "This form is only for general enquiry. Do not share highly sensitive case details here.",
        "message": "Message",
        "submit_enquiry": "Submit Enquiry",
        "enquiry_success": "Your enquiry has been saved successfully.",

        "contact_title": "Contact",
        "whatsapp": "💬 WhatsApp Chat",
        "call_now": "📞 Call Now",
        "send_email": "✉️ Send Email",
        "office_details": "Office Details",
        "office_hours": "Office Hours",
        "office_hours_text": "Monday to Saturday<br>10:00 AM to 6:00 PM",
        "office_map": "Office Location Map",
        "court_location_info": "Court Location Information",
        "upperpally": "Upperpally Rajendranagar Court",
        "chevella": "Chevella Court",
        "kukatpally": "Kukatpally Court",
        "court_desc_1": "Location information for Rajendranagar / Upperpally court-related visits and general reference. Please confirm court timings and case listing from official sources.",
        "court_desc_2": "Location information for Chevella court-related visits and general reference. Please confirm court timings and case listing from official sources.",
        "court_desc_3": "Location information for Kukatpally court-related visits and general reference. Please confirm court timings and case listing from official sources.",

        "admin_title": "Admin Dashboard",
        "admin_password": "Enter Admin Password",
        "admin_success": "Admin login successful.",
        "wrong_password": "Incorrect password.",
        "total_appointments": "Total Appointments",
        "total_enquiries": "Total Enquiries",
        "appointment_requests": "Appointment Requests",
        "enquiries": "Enquiries",
        "no_appointments": "No appointment records found.",
        "no_enquiries": "No enquiry records found.",

        "footer": "This website is for general information only and is not intended as advertisement, solicitation, or legal advice.",
        "loading": "Loading premium advocate portal..."
    },

    "Telugu": {
        "advocate_name": "పెద్దర్గల్ల మహేష్",
        "education_value": "బి.ఏ. ఎల్‌.ఎల్‌.బి",
        "address_value": "అత్తాపూర్, హైదరాబాద్, తెలంగాణ",
        "bar_council_value": "తెలంగాణ బార్ కౌన్సిల్",
        "court_info_value": "అప్పర్‌పల్లి రాజేంద్రనగర్ కోర్టు, చేవెళ్ల కోర్టు, కూకట్‌పల్లి కోర్టు",

        "disclaimer_title": "⚖️ నిరాకరణ",
        "disclaimer_1": "భారత బార్ కౌన్సిల్ నిబంధనల ప్రకారం, న్యాయవాదులు ప్రకటనలు ఇవ్వడం లేదా క్లయింట్లను ఆకర్షించడం అనుమతించబడదు.",
        "disclaimer_2": "ఈ వెబ్‌సైట్ అడ్వకేట్ ఆఫీస్ గురించి సాధారణ సమాచారం కోసం మాత్రమే. ఇక్కడ ఇచ్చిన సమాచారం నేరుగా న్యాయ సలహాగా పరిగణించరాదు.",
        "disclaimer_3": "మీరు ఈ వెబ్‌సైట్‌ను మీ స్వంత సమాచారం కోసం స్వచ్ఛందంగా చూస్తున్నారని కొనసాగడం ద్వారా అంగీకరిస్తున్నారు. ఈ వెబ్‌సైట్‌ను ఉపయోగించడం వల్ల అడ్వకేట్-క్లయింట్ సంబంధం ఏర్పడదు.",
        "agree": "నేను అంగీకరిస్తున్నాను మరియు కొనసాగండి",

        "home": "హోమ్",
        "about": "గురించి",
        "practice_areas": "ప్రాక్టీస్ ప్రాంతాలు",
        "appointment": "అపాయింట్మెంట్",
        "enquiry": "విచారణ",
        "contact": "సంప్రదించండి",
        "admin": "అడ్మిన్",

        "home_title": "అడ్వకేట్ ఆఫీస్ సమాచారం పోర్టల్",
        "home_para": "ప్రాక్టీస్ ప్రాంతాలు, ఆఫీస్ వివరాలు, కోర్టు సమాచారం మరియు అపాయింట్మెంట్ అభ్యర్థన ప్రక్రియ గురించి సాధారణ సమాచారం అందించే ప్రొఫెషనల్ పోర్టల్.",
        "note": "గమనిక",
        "home_note": "ఈ వెబ్‌సైట్ ప్రకటన, క్లయింట్లను ఆకర్షించడం లేదా నేరుగా న్యాయ సలహా ఇవ్వడం కోసం కాదు.",
        "office_info": "ఆఫీస్ సమాచారం",

        "practice_card_title": "⚖️ ప్రాక్టీస్ ప్రాంతాలు",
        "practice_card_text": "సివిల్, క్రిమినల్, ఫ్యామిలీ, ప్రాపర్టీ, కన్స్యూమర్ మరియు లీగల్ డాక్యుమెంటేషన్ విషయాలకు సంబంధించిన సాధారణ సమాచారం.",
        "appointment_card_title": "📅 అపాయింట్మెంట్ అభ్యర్థన",
        "appointment_card_text": "సందర్శకులు కన్సల్టేషన్ అభ్యర్థన సమర్పించవచ్చు. అందుబాటులో ఉన్న సమయం ఆధారంగా ఆఫీస్ సంప్రదించవచ్చు.",
        "court_card_title": "📍 కోర్టు సమాచారం",
        "court_card_text": "ఆఫీస్ లొకేషన్, కోర్టు లొకేషన్ సమాచారం, సంప్రదింపు వివరాలు మరియు అపాయింట్మెంట్ ప్రక్రియ.",

        "advocate": "అడ్వకేట్",
        "registration": "రిజిస్ట్రేషన్",
        "office_address": "ఆఫీస్ చిరునామా",

        "about_title": "అడ్వకేట్ గురించి",
        "education": "విద్యార్హత",
        "bar_council": "బార్ కౌన్సిల్",
        "enrollment_number": "ఎన్రోల్మెంట్ నంబర్",
        "office_location": "ఆఫీస్ లొకేషన్",
        "phone": "ఫోన్",
        "email": "ఇమెయిల్",
        "court_information": "కోర్టు సమాచారం",
        "about_text": "ఈ విభాగం అడ్వకేట్, ఆఫీస్ లొకేషన్, రిజిస్ట్రేషన్ వివరాలు మరియు లీగల్ ప్రాక్టీస్ ప్రాంతాల గురించి సాధారణ వృత్తిపరమైన సమాచారం అందిస్తుంది.",

        "practice_title": "ప్రాక్టీస్ ప్రాంతాలు",
        "civil": "సివిల్ విషయాలు",
        "civil_text": "సివిల్ వివాదాలు, రికవరీ విషయాలు, ఒప్పందాలు మరియు సివిల్ పరిష్కారాలకు సంబంధించిన సాధారణ సమాచారం.",
        "family": "కుటుంబ విషయాలు",
        "family_text": "వివాహ సంబంధిత విషయాలు, మెయింటెనెన్స్ మరియు కుటుంబ సమస్యలకు సంబంధించిన సమాచారం.",
        "property": "ప్రాపర్టీ విషయాలు",
        "property_text": "ప్రాపర్టీ డాక్యుమెంట్లు, టైటిల్ వెరిఫికేషన్, వివాదాలు మరియు విభజన విషయాలకు సంబంధించిన సమాచారం.",
        "criminal": "క్రిమినల్ విషయాలు",
        "criminal_text": "ఫిర్యాదులు, FIR ప్రక్రియ, బెయిల్ మరియు క్రిమినల్ ప్రొసీజర్ గురించి సమాచారం.",
        "consumer": "కన్స్యూమర్ విషయాలు",
        "consumer_text": "కన్స్యూమర్ ఫిర్యాదులు, సేవా సమస్యలు మరియు లోపభూయిష్ట ఉత్పత్తులకు సంబంధించిన సమాచారం.",
        "legal_doc": "లీగల్ డాక్యుమెంటేషన్",
        "legal_doc_text": "లీగల్ నోటీసులు, ఒప్పందాలు, అఫిడవిట్లు, పిటిషన్లు మరియు డ్రాఫ్టింగ్ గురించి సమాచారం.",
        "general_awareness": "ఇక్కడ ఇచ్చిన సమాచారం సాధారణ అవగాహన కోసం మాత్రమే. ప్రత్యేక కేసుకు న్యాయ సలహాగా పరిగణించరాదు.",

        "appointment_title": "అపాయింట్మెంట్ అభ్యర్థన",
        "appointment_note": "ఈ ఫారం సమర్పించడం వల్ల అడ్వకేట్-క్లయింట్ సంబంధం ఏర్పడదు. అందుబాటులో ఉన్న సమయం ఆధారంగా ఆఫీస్ మీతో సంప్రదించవచ్చు.",
        "select_matter_type": "కేసు రకాన్ని ఎంచుకోండి",
        "full_name": "పూర్తి పేరు",
        "phone_number": "ఫోన్ నంబర్",
        "email_address": "ఇమెయిల్ చిరునామా",
        "preferred_date": "అభిరుచి తేదీ",
        "brief_description": "మీ విషయాన్ని సంక్షిప్తంగా వివరించండి",
        "submit_request": "అభ్యర్థన సమర్పించండి",
        "name_phone_error": "దయచేసి పేరు మరియు ఫోన్ నంబర్ నమోదు చేయండి.",
        "appointment_success": "మీ అపాయింట్మెంట్ అభ్యర్థన విజయవంతంగా సేవ్ అయింది.",
        "email_sent": "ఆఫీస్‌కు ఇమెయిల్ నోటిఫికేషన్ పంపబడింది.",
        "email_optional": "ఇమెయిల్ నోటిఫికేషన్ ఐచ్ఛికం మరియు ఇంకా సెటప్ చేయలేదు.",

        "enquiry_title": "విచారణ ఫారం",
        "enquiry_warning": "ఈ ఫారం సాధారణ విచారణ కోసం మాత్రమే. ఇక్కడ అత్యంత సున్నితమైన కేసు వివరాలు పంచుకోవద్దు.",
        "message": "సందేశం",
        "submit_enquiry": "విచారణ సమర్పించండి",
        "enquiry_success": "మీ విచారణ విజయవంతంగా సేవ్ అయింది.",

        "contact_title": "సంప్రదించండి",
        "whatsapp": "💬 వాట్సాప్ చాట్",
        "call_now": "📞 ఇప్పుడే కాల్ చేయండి",
        "send_email": "✉️ ఇమెయిల్ పంపండి",
        "office_details": "ఆఫీస్ వివరాలు",
        "office_hours": "ఆఫీస్ సమయం",
        "office_hours_text": "సోమవారం నుండి శనివారం<br>ఉదయం 10:00 నుండి సాయంత్రం 6:00 వరకు",
        "office_map": "ఆఫీస్ లొకేషన్ మ్యాప్",
        "court_location_info": "కోర్టు లొకేషన్ సమాచారం",
        "upperpally": "అప్పర్‌పల్లి రాజేంద్రనగర్ కోర్టు",
        "chevella": "చేవెళ్ల కోర్టు",
        "kukatpally": "కూకట్‌పల్లి కోర్టు",
        "court_desc_1": "రాజేంద్రనగర్ / అప్పర్‌పల్లి కోర్టు సందర్శనల కోసం సాధారణ లొకేషన్ సమాచారం. కోర్టు సమయం మరియు కేసు లిస్టింగ్‌ను అధికారిక వనరుల ద్వారా నిర్ధారించండి.",
        "court_desc_2": "చేవెళ్ల కోర్టు సందర్శనల కోసం సాధారణ లొకేషన్ సమాచారం. కోర్టు సమయం మరియు కేసు లిస్టింగ్‌ను అధికారిక వనరుల ద్వారా నిర్ధారించండి.",
        "court_desc_3": "కూకట్‌పల్లి కోర్టు సందర్శనల కోసం సాధారణ లొకేషన్ సమాచారం. కోర్టు సమయం మరియు కేసు లిస్టింగ్‌ను అధికారిక వనరుల ద్వారా నిర్ధారించండి.",

        "admin_title": "అడ్మిన్ డ్యాష్‌బోర్డ్",
        "admin_password": "అడ్మిన్ పాస్‌వర్డ్ నమోదు చేయండి",
        "admin_success": "అడ్మిన్ లాగిన్ విజయవంతమైంది.",
        "wrong_password": "తప్పు పాస్‌వర్డ్.",
        "total_appointments": "మొత్తం అపాయింట్మెంట్లు",
        "total_enquiries": "మొత్తం విచారణలు",
        "appointment_requests": "అపాయింట్మెంట్ అభ్యర్థనలు",
        "enquiries": "విచారణలు",
        "no_appointments": "అపాయింట్మెంట్ రికార్డులు లేవు.",
        "no_enquiries": "విచారణ రికార్డులు లేవు.",

        "footer": "ఈ వెబ్‌సైట్ సాధారణ సమాచారం కోసం మాత్రమే. ఇది ప్రకటన, క్లయింట్లను ఆకర్షించడం లేదా న్యాయ సలహా కోసం కాదు.",
        "loading": "ప్రీమియం అడ్వకేట్ పోర్టల్ లోడ్ అవుతోంది..."
    },
"Hindi": {
        "advocate_name": "पेड्डार्गल्ला महेश",
        "education_value": "बी.ए. एल.एल.बी",
        "address_value": "अत्तापुर, हैदराबाद, तेलंगाना",
        "bar_council_value": "तेलंगाना बार काउंसिल",
        "court_info_value": "उप्परपल्ली राजेंद्रनगर कोर्ट, चेवेल्ला कोर्ट, कुकटपल्ली कोर्ट",

        "disclaimer_title": "⚖️ अस्वीकरण",
        "disclaimer_1": "बार काउंसिल ऑफ इंडिया के नियमों के अनुसार, अधिवक्ताओं को विज्ञापन करने या काम मांगने की अनुमति नहीं है।",
        "disclaimer_2": "यह वेबसाइट केवल अधिवक्ता कार्यालय के बारे में सामान्य जानकारी के लिए है। यहां दी गई जानकारी को कानूनी सलाह नहीं माना जाना चाहिए।",
        "disclaimer_3": "आगे बढ़कर आप पुष्टि करते हैं कि आप यह वेबसाइट अपनी जानकारी के लिए स्वेच्छा से देख रहे हैं। इस वेबसाइट के उपयोग से अधिवक्ता-क्लाइंट संबंध नहीं बनता।",
        "agree": "मैं सहमत हूं और आगे बढ़ें",

        "home": "होम",
        "about": "परिचय",
        "practice_areas": "प्रैक्टिस क्षेत्र",
        "appointment": "अपॉइंटमेंट",
        "enquiry": "पूछताछ",
        "contact": "संपर्क",
        "admin": "एडमिन",

        "home_title": "अधिवक्ता कार्यालय सूचना पोर्टल",
        "home_para": "प्रैक्टिस क्षेत्रों, कार्यालय विवरण, कोर्ट जानकारी और अपॉइंटमेंट अनुरोध प्रक्रिया के बारे में सामान्य जानकारी देने वाला प्रोफेशनल पोर्टल।",
        "note": "नोट",
        "home_note": "यह वेबसाइट विज्ञापन, काम मांगने या सीधे कानूनी सलाह देने के लिए नहीं है।",
        "office_info": "कार्यालय जानकारी",

        "practice_card_title": "⚖️ प्रैक्टिस क्षेत्र",
        "practice_card_text": "सिविल, क्रिमिनल, फैमिली, प्रॉपर्टी, कंज्यूमर और कानूनी दस्तावेज़ मामलों से संबंधित सामान्य जानकारी।",
        "appointment_card_title": "📅 अपॉइंटमेंट अनुरोध",
        "appointment_card_text": "आगंतुक परामर्श अनुरोध जमा कर सकते हैं। उपलब्धता के आधार पर कार्यालय संपर्क कर सकता है।",
        "court_card_title": "📍 कोर्ट जानकारी",
        "court_card_text": "कार्यालय लोकेशन, कोर्ट लोकेशन जानकारी, संपर्क विवरण और अपॉइंटमेंट प्रक्रिया।",

        "advocate": "अधिवक्ता",
        "registration": "पंजीकरण",
        "office_address": "कार्यालय पता",

        "about_title": "अधिवक्ता का परिचय",
        "education": "शिक्षा",
        "bar_council": "बार काउंसिल",
        "enrollment_number": "एनरोलमेंट नंबर",
        "office_location": "कार्यालय लोकेशन",
        "phone": "फोन",
        "email": "ईमेल",
        "court_information": "कोर्ट जानकारी",
        "about_text": "यह भाग अधिवक्ता, कार्यालय लोकेशन, पंजीकरण विवरण और कानूनी प्रैक्टिस क्षेत्रों के बारे में सामान्य पेशेवर जानकारी देता है।",

        "practice_title": "प्रैक्टिस क्षेत्र",
        "civil": "सिविल मामले",
        "civil_text": "सिविल विवाद, रिकवरी मामले, अनुबंध और सिविल उपचार से संबंधित सामान्य जानकारी।",
        "family": "फैमिली मामले",
        "family_text": "वैवाहिक मुद्दों, मेंटेनेंस और परिवार से संबंधित मामलों की जानकारी।",
        "property": "प्रॉपर्टी मामले",
        "property_text": "प्रॉपर्टी दस्तावेज़, टाइटल वेरिफिकेशन, विवाद और विभाजन मामलों की जानकारी।",
        "criminal": "क्रिमिनल मामले",
        "criminal_text": "शिकायतों, FIR प्रक्रिया, जमानत और क्रिमिनल प्रक्रिया की जानकारी।",
        "consumer": "कंज्यूमर मामले",
        "consumer_text": "कंज्यूमर शिकायतों, सेवा समस्याओं और खराब उत्पादों से संबंधित जानकारी।",
        "legal_doc": "कानूनी दस्तावेज़",
        "legal_doc_text": "कानूनी नोटिस, समझौते, हलफनामे, याचिकाएं और ड्राफ्टिंग की जानकारी।",
        "general_awareness": "यहां दी गई जानकारी केवल सामान्य जागरूकता के लिए है और किसी विशेष मामले के लिए कानूनी सलाह नहीं मानी जानी चाहिए।",

        "appointment_title": "अपॉइंटमेंट अनुरोध",
        "appointment_note": "यह फॉर्म जमा करने से अधिवक्ता-क्लाइंट संबंध नहीं बनता। उपलब्धता के आधार पर कार्यालय आपसे संपर्क कर सकता है।",
        "select_matter_type": "मामले का प्रकार चुनें",
        "full_name": "पूरा नाम",
        "phone_number": "फोन नंबर",
        "email_address": "ईमेल पता",
        "preferred_date": "पसंदीदा तारीख",
        "brief_description": "अपने मामले का संक्षिप्त विवरण",
        "submit_request": "अनुरोध जमा करें",
        "name_phone_error": "कृपया नाम और फोन नंबर दर्ज करें।",
        "appointment_success": "आपका अपॉइंटमेंट अनुरोध सफलतापूर्वक सेव हो गया।",
        "email_sent": "कार्यालय को ईमेल नोटिफिकेशन भेजा गया।",
        "email_optional": "ईमेल नोटिफिकेशन वैकल्पिक है और अभी सेट नहीं है।",

        "enquiry_title": "पूछताछ फॉर्म",
        "enquiry_warning": "यह फॉर्म केवल सामान्य पूछताछ के लिए है। यहां बहुत संवेदनशील केस जानकारी साझा न करें।",
        "message": "संदेश",
        "submit_enquiry": "पूछताछ जमा करें",
        "enquiry_success": "आपकी पूछताछ सफलतापूर्वक सेव हो गई।",

        "contact_title": "संपर्क",
        "whatsapp": "💬 व्हाट्सऐप चैट",
        "call_now": "📞 अभी कॉल करें",
        "send_email": "✉️ ईमेल भेजें",
        "office_details": "कार्यालय विवरण",
        "office_hours": "कार्यालय समय",
        "office_hours_text": "सोमवार से शनिवार<br>सुबह 10:00 से शाम 6:00 तक",
        "office_map": "कार्यालय लोकेशन मैप",
        "court_location_info": "कोर्ट लोकेशन जानकारी",
        "upperpally": "उप्परपल्ली राजेंद्रनगर कोर्ट",
        "chevella": "चेवेल्ला कोर्ट",
        "kukatpally": "कुकटपल्ली कोर्ट",
        "court_desc_1": "राजेंद्रनगर / उप्परपल्ली कोर्ट से संबंधित यात्राओं के लिए सामान्य लोकेशन जानकारी। कोर्ट समय और केस लिस्टिंग आधिकारिक स्रोतों से पुष्टि करें।",
        "court_desc_2": "चेवेल्ला कोर्ट से संबंधित यात्राओं के लिए सामान्य लोकेशन जानकारी। कोर्ट समय और केस लिस्टिंग आधिकारिक स्रोतों से पुष्टि करें।",
        "court_desc_3": "कुकटपल्ली कोर्ट से संबंधित यात्राओं के लिए सामान्य लोकेशन जानकारी। कोर्ट समय और केस लिस्टिंग आधिकारिक स्रोतों से पुष्टि करें।",

        "admin_title": "एडमिन डैशबोर्ड",
        "admin_password": "एडमिन पासवर्ड दर्ज करें",
        "admin_success": "एडमिन लॉगिन सफल।",
        "wrong_password": "गलत पासवर्ड।",
        "total_appointments": "कुल अपॉइंटमेंट",
        "total_enquiries": "कुल पूछताछ",
        "appointment_requests": "अपॉइंटमेंट अनुरोध",
        "enquiries": "पूछताछ",
        "no_appointments": "कोई अपॉइंटमेंट रिकॉर्ड नहीं मिला।",
        "no_enquiries": "कोई पूछताछ रिकॉर्ड नहीं मिला।",

        "footer": "यह वेबसाइट केवल सामान्य जानकारी के लिए है और विज्ञापन, काम मांगने या कानूनी सलाह के लिए नहीं है।",
        "loading": "प्रीमियम अधिवक्ता पोर्टल लोड हो रहा है..."
    }
}


# ---------------- LANGUAGE SELECTOR ----------------
language = st.selectbox(
    "🌐 Select Language / భాషను ఎంచుకోండి / भाषा चुनें",
    ["English", "Telugu", "Hindi"],
    index=0
)

T = TEXT[language]

ADVOCATE_NAME = T["advocate_name"]
EDUCATION = T["education_value"]
ADDRESS = T["address_value"]
BAR_COUNCIL = T["bar_council_value"]
COURT_INFO = T["court_info_value"]


# ---------------- HELPER FUNCTIONS ----------------
def send_email_notification(subject, body):
    try:
        sender_email = st.secrets["email"]["sender_email"]
        app_password = st.secrets["email"]["app_password"]
        receiver_email = st.secrets["email"]["receiver_email"]

        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg.set_content(body)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(sender_email, app_password)
            smtp.send_message(msg)

        return True

    except Exception:
        return False


def action_buttons():
    btn1, btn2, btn3 = st.columns(3)

    with btn1:
        st.markdown(
            f"""
            <a href="{WHATSAPP_LINK}" target="_blank" class="action-btn whatsapp-btn">
            {T["whatsapp"]}
            </a>
            """,
            unsafe_allow_html=True
        )

    with btn2:
        st.markdown(
            f"""
            <a href="{CALL_LINK}" class="action-btn call-btn">
            {T["call_now"]}
            </a>
            """,
            unsafe_allow_html=True
        )

    with btn3:
        st.markdown(
            f"""
            <a href="{EMAIL_LINK}" class="action-btn email-btn">
            {T["send_email"]}
            </a>
            """,
            unsafe_allow_html=True
        )


# ---------------- PREMIUM CSS + ANIMATIONS ----------------
st.markdown("""
<style>
@keyframes fadeUp {
    0% {
        opacity: 0;
        transform: translateY(28px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes premiumGlow {
    0% {
        box-shadow: 0 0 18px rgba(201, 154, 46, 0.25);
    }
    50% {
        box-shadow: 0 0 42px rgba(201, 154, 46, 0.55);
    }
    100% {
        box-shadow: 0 0 18px rgba(201, 154, 46, 0.25);
    }
}

@keyframes floatHero {
    0% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-6px);
    }
    100% {
        transform: translateY(0px);
    }
}

@keyframes shine {
    0% {
        background-position: -200% center;
    }
    100% {
        background-position: 200% center;
    }
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
    animation: fadeUp 0.9s ease;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(201,154,46,0.13), transparent 32%),
        radial-gradient(circle at top right, rgba(6,27,46,0.13), transparent 34%),
        linear-gradient(135deg, #F5F7FA, #EEF2F6);
}

.hero {
    background:
        linear-gradient(135deg, rgba(4, 18, 32, 0.96), rgba(12, 43, 69, 0.93)),
        radial-gradient(circle at top right, rgba(242, 210, 122, 0.35), transparent 30%);
    padding: 78px 58px;
    border-radius: 28px;
    color: white;
    border: 1px solid rgba(242, 210, 122, 0.35);
    animation: premiumGlow 4s ease-in-out infinite, floatHero 5s ease-in-out infinite;
    position: relative;
    overflow: hidden;
}

.hero:before {
    content: "";
    position: absolute;
    top: 0;
    left: -80%;
    width: 55%;
    height: 100%;
    background: linear-gradient(120deg, transparent, rgba(255,255,255,0.14), transparent);
    animation: shine 5s infinite;
}

.hero h1 {
    font-size: 50px;
    margin-bottom: 10px;
    color: #FFFFFF;
    letter-spacing: 0.4px;
}

.hero p {
    font-size: 18px;
    line-height: 1.7;
    color: #E9EEF5;
}

.gold-line {
    width: 95px;
    height: 5px;
    background: linear-gradient(90deg, #C99A2E, #F2D27A, #C99A2E);
    background-size: 200% auto;
    margin-bottom: 22px;
    border-radius: 10px;
    animation: shine 3.5s linear infinite;
}

.card {
    background: rgba(255, 255, 255, 0.88);
    backdrop-filter: blur(12px);
    padding: 28px;
    border-radius: 22px;
    min-height: 185px;
    border: 1px solid rgba(226, 231, 238, 0.9);
    box-shadow: 0px 10px 30px rgba(8, 31, 55, 0.10);
    transition: all 0.35s ease;
    animation: fadeUp 0.8s ease;
}

.card:hover {
    transform: translateY(-8px) scale(1.015);
    box-shadow: 0px 20px 42px rgba(8, 31, 55, 0.18);
    border: 1px solid rgba(201, 154, 46, 0.65);
}

.card h3 {
    color: #061B2E;
    margin-bottom: 12px;
}

.card p, .card li {
    color: #4A5568;
    line-height: 1.6;
}

.dark-card {
    background:
        linear-gradient(135deg, #061B2E, #0D3558),
        radial-gradient(circle at top right, rgba(242,210,122,0.24), transparent 35%);
    color: white;
    padding: 28px;
    border-radius: 22px;
    min-height: 145px;
    box-shadow: 0px 12px 32px rgba(8, 31, 55, 0.20);
    transition: all 0.35s ease;
    animation: fadeUp 0.9s ease;
}

.dark-card:hover {
    transform: translateY(-7px);
    box-shadow: 0px 20px 44px rgba(8, 31, 55, 0.28);
}

.dark-card h4 {
    color: #F2D27A;
    margin-bottom: 8px;
}

.dark-card p {
    color: white;
}

.disclaimer-box {
    background-color: #FFFFFF;
    padding: 32px;
    border-left: 7px solid #C99A2E;
    border-radius: 22px;
    font-size: 16px;
    line-height: 1.7;
    box-shadow: 0px 12px 32px rgba(8, 31, 55, 0.10);
    animation: fadeUp 0.8s ease;
}

.small-note {
    background-color: #FFF7E0;
    padding: 18px;
    border-radius: 16px;
    border-left: 6px solid #C99A2E;
    color: #3A2A08;
    box-shadow: 0px 8px 20px rgba(201,154,46,0.12);
    animation: fadeUp 0.8s ease;
}

.section-title {
    color: #061B2E;
    font-size: 36px;
    font-weight: 800;
    letter-spacing: 0.2px;
}

.action-btn {
    padding: 16px 18px;
    border-radius: 16px;
    text-decoration: none !important;
    font-weight: 800;
    display: block;
    text-align: center;
    margin-bottom: 12px;
    box-shadow: 0px 10px 26px rgba(8, 31, 55, 0.13);
    transition: all 0.3s ease;
}

.action-btn:hover {
    transform: translateY(-5px) scale(1.02);
    box-shadow: 0px 18px 38px rgba(8, 31, 55, 0.22);
}

.whatsapp-btn {
    background-color: #25D366;
    color: white !important;
}

.call-btn {
    background-color: #061B2E;
    color: white !important;
}

.email-btn {
    background-color: #C99A2E;
    color: #061B2E !important;
}

.footer {
    background:
        linear-gradient(135deg, #061B2E, #0D3558);
    color: #DDE7F0;
    padding: 28px;
    border-radius: 22px;
    text-align: center;
    margin-top: 30px;
    border: 1px solid rgba(242,210,122,0.20);
    box-shadow: 0px 10px 30px rgba(8, 31, 55, 0.22);
    animation: fadeUp 0.9s ease;
}

.footer b {
    color: #F2D27A;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOADING ANIMATION ----------------
if "loaded" not in st.session_state:
    with st.spinner(T["loading"]):
        time.sleep(1.2)
    st.session_state.loaded = True


# ---------------- DISCLAIMER FIRST ----------------
if "accepted" not in st.session_state:
    st.session_state.accepted = False

if not st.session_state.accepted:
    st.title(T["disclaimer_title"])

    st.markdown(f"""
    <div class="disclaimer-box">
    <p>{T["disclaimer_1"]}</p>
    <p>{T["disclaimer_2"]}</p>
    <p>{T["disclaimer_3"]}</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button(T["agree"]):
        st.session_state.accepted = True
        st.rerun()

    st.stop()


# ---------------- TOP NAVIGATION BAR ----------------
nav_options = [
    T["home"],
    T["about"],
    T["practice_areas"],
    T["appointment"],
    T["enquiry"],
    T["contact"],
    T["admin"]
]

selected = option_menu(
    menu_title=None,
    options=nav_options,
    icons=[
        "house-door-fill",
        "person-badge-fill",
        "briefcase-fill",
        "calendar-check-fill",
        "chat-dots-fill",
        "telephone-fill",
        "lock-fill"
    ],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {
            "padding": "9px",
            "background-color": "#061B2E",
            "border-radius": "20px",
            "box-shadow": "0px 10px 28px rgba(0,0,0,0.22)"
        },
        "icon": {
            "color": "#F2D27A",
            "font-size": "18px"
        },
        "nav-link": {
            "font-size": "14px",
            "text-align": "center",
            "margin": "0px",
            "color": "#FFFFFF",
            "border-radius": "15px",
            "padding": "12px 12px"
        },
        "nav-link-selected": {
            "background-color": "#C99A2E",
            "color": "#061B2E",
            "font-weight": "800"
        },
    }
)

st.write("")


# ---------------- HOME PAGE ----------------
if selected == T["home"]:
    st.markdown(f"""
    <div class="hero">
        <div class="gold-line"></div>
        <h1>{T["home_title"]}</h1>
        <p>{T["home_para"]}</p>
        <p><b>{T["advocate"]}:</b> {ADVOCATE_NAME}, {EDUCATION}</p>
        <p><b>{T["note"]}:</b> {T["home_note"]}</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    action_buttons()

    st.write("")
    st.markdown(f'<div class="section-title">{T["office_info"]}</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="card">
        <h3>{T["practice_card_title"]}</h3>
        <p>{T["practice_card_text"]}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card">
        <h3>{T["appointment_card_title"]}</h3>
        <p>{T["appointment_card_text"]}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="card">
        <h3>{T["court_card_title"]}</h3>
        <p>{T["court_card_text"]}</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="dark-card">
        <h4>{T["advocate"]}</h4>
        <p>{ADVOCATE_NAME}<br>{EDUCATION}</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="dark-card">
        <h4>{T["registration"]}</h4>
        <p>{BAR_COUNCIL}<br>{ENROLLMENT_NO}</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="dark-card">
        <h4>{T["office_address"]}</h4>
        <p>{ADDRESS}</p>
        </div>
        """, unsafe_allow_html=True)
# ---------------- ABOUT PAGE ----------------
elif selected == T["about"]:
    st.markdown(f'<div class="section-title">{T["about_title"]}</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1.5])

    with col1:
        import os

        image_path = os.path.join(os.getcwd(), "advocate.jpg")

        if os.path.exists(image_path):
            st.image(image_path, caption=ADVOCATE_NAME, use_container_width=True)
        else:
            st.error("Image not found. Check file location.")
            st.write("Current folder:", os.getcwd())
            st.write("Files:", os.listdir())

    with col2:
        st.markdown(f"""
        <div class="card">
        <h3>{ADVOCATE_NAME}</h3>
        <p><b>{T["education"]}:</b> {EDUCATION}</p>
        <p><b>{T["bar_council"]}:</b> {BAR_COUNCIL}</p>
        <p><b>{T["enrollment_number"]}:</b> {ENROLLMENT_NO}</p>
        <p><b>{T["office_location"]}:</b> {ADDRESS}</p>
        <p><b>{T["phone"]}:</b> {PHONE}</p>
        <p><b>{T["email"]}:</b> {EMAIL}</p>
        <p><b>{T["court_information"]}:</b> {COURT_INFO}</p>
        <p><b>Experience:</b> 2026 - Present</p>
        <p>{T["about_text"]}</p>
        </div>
        """, unsafe_allow_html=True)
# ---------------- PRACTICE AREAS PAGE ----------------
elif selected == T["practice_areas"]:
    st.markdown(f'<div class="section-title">{T["practice_title"]}</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    areas = [
        (T["civil"], T["civil_text"]),
        (T["family"], T["family_text"]),
        (T["property"], T["property_text"]),
        (T["criminal"], T["criminal_text"]),
        (T["consumer"], T["consumer_text"]),
        (T["legal_doc"], T["legal_doc_text"])
    ]

    col1, col2, col3 = st.columns(3)

    for index, area in enumerate(areas):
        title, description = area
        selected_col = [col1, col2, col3][index % 3]

        with selected_col:
            st.markdown(f"""
            <div class="card">
            <h3>{title}</h3>
            <p>{description}</p>
            </div>
            <br>
            """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="small-note">
    {T["general_awareness"]}
    </div>
    """, unsafe_allow_html=True)


# ---------------- APPOINTMENT PAGE ----------------
elif selected == T["appointment"]:
    st.markdown(f'<div class="section-title">{T["appointment_title"]}</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="small-note">
    {T["appointment_note"]}
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    with st.form("appointment_form"):
        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input(T["full_name"])
            phone = st.text_input(T["phone_number"])

        with col2:
            email = st.text_input(T["email_address"])
            preferred_date = st.date_input(T["preferred_date"])

        matter_type = st.selectbox(
            T["select_matter_type"],
            [T["civil"], T["criminal"], T["family"], T["property"], T["consumer"], T["legal_doc"]]
        )

        message = st.text_area(T["brief_description"])

        submitted = st.form_submit_button(T["submit_request"])

        if submitted:
            if name == "" or phone == "":
                st.error(T["name_phone_error"])
            else:
                save_appointment(name, phone, email, matter_type, preferred_date, message)

                email_sent = send_email_notification(
                    "New Appointment Request",
                    f"""
New appointment request received.

Name: {name}
Phone: {phone}
Email: {email}
Matter Type: {matter_type}
Preferred Date: {preferred_date}
Message: {message}
                    """
                )

                st.success(T["appointment_success"])

                if email_sent:
                    st.success(T["email_sent"])
                else:
                    st.info(T["email_optional"])


# ---------------- ENQUIRY PAGE ----------------
elif selected == T["enquiry"]:
    st.markdown(f'<div class="section-title">{T["enquiry_title"]}</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    st.warning(T["enquiry_warning"])

    with st.form("enquiry_form"):
        name = st.text_input(T["full_name"])
        phone = st.text_input(T["phone_number"])
        email = st.text_input(T["email_address"])

        matter_type = st.selectbox(
            T["select_matter_type"],
            [T["civil"], T["criminal"], T["family"], T["property"], T["consumer"], T["legal_doc"]]
        )

        message = st.text_area(T["message"])

        submitted = st.form_submit_button(T["submit_enquiry"])

        if submitted:
            if name == "" or phone == "":
                st.error(T["name_phone_error"])
            else:
                save_enquiry(name, phone, email, matter_type, message)

                email_sent = send_email_notification(
                    "New Enquiry Received",
                    f"""
New enquiry received.

Name: {name}
Phone: {phone}
Email: {email}
Matter Type: {matter_type}
Message: {message}
                    """
                )

                st.success(T["enquiry_success"])

                if email_sent:
                    st.success(T["email_sent"])
                else:
                    st.info(T["email_optional"])
# ---------------- CONTACT PAGE ----------------
elif selected == T["contact"]:
    st.markdown(f'<div class="section-title">{T["contact_title"]}</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    action_buttons()

    col1, col2 = st.columns([1, 1.5])

    with col1:
        st.markdown(f"""
        <div class="card">
        <h3>{T["office_details"]}</h3>
        <p><b>{T["advocate"]}:</b> {ADVOCATE_NAME}</p>
        <p><b>{T["education"]}:</b> {EDUCATION}</p>
        <p><b>{T["bar_council"]}:</b> {BAR_COUNCIL}</p>
        <p><b>{T["enrollment_number"]}:</b> {ENROLLMENT_NO}</p>
        <p><b>{T["phone"]}:</b> {PHONE}</p>
        <p><b>{T["email"]}:</b> {EMAIL}</p>
        <p><b>{T["office_address"]}:</b> {ADDRESS}</p>
        <p><b>{T["office_hours"]}:</b><br>{T["office_hours_text"]}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.subheader(T["office_map"])

        st.components.v1.html(
            """
            <iframe 
            src="https://www.google.com/maps?q=Attapur%20Hyderabad%20Telangana&output=embed"
            width="100%" 
            height="390" 
            style="border:0; border-radius:18px;" 
            allowfullscreen="" 
            loading="lazy">
            </iframe>
            """,
            height=410
        )

    st.write("")
    st.subheader(T["court_location_info"])

    court1, court2, court3 = st.columns(3)

    with court1:
        st.markdown(f"""
        <div class="card">
        <h3>{T["upperpally"]}</h3>
        <p>{T["court_desc_1"]}</p>
        </div>
        """, unsafe_allow_html=True)

        st.components.v1.html(
            """
            <iframe 
            src="https://www.google.com/maps?q=Upperpally%20Rajendranagar%20Court%20Hyderabad&output=embed"
            width="100%" 
            height="260" 
            style="border:0; border-radius:18px;" 
            allowfullscreen="" 
            loading="lazy">
            </iframe>
            """,
            height=280
        )

    with court2:
        st.markdown(f"""
        <div class="card">
        <h3>{T["chevella"]}</h3>
        <p>{T["court_desc_2"]}</p>
        </div>
        """, unsafe_allow_html=True)

        st.components.v1.html(
            """
            <iframe 
            src="https://www.google.com/maps?q=Chevella%20Court%20Telangana&output=embed"
            width="100%" 
            height="260" 
            style="border:0; border-radius:18px;" 
            allowfullscreen="" 
            loading="lazy">
            </iframe>
            """,
            height=280
        )

    with court3:
        st.markdown(f"""
        <div class="card">
        <h3>{T["kukatpally"]}</h3>
        <p>{T["court_desc_3"]}</p>
        </div>
        """, unsafe_allow_html=True)

        st.components.v1.html(
            """
            <iframe 
            src="https://www.google.com/maps?q=Kukatpally%20Court%20Hyderabad&output=embed"
            width="100%" 
            height="260" 
            style="border:0; border-radius:18px;" 
            allowfullscreen="" 
            loading="lazy">
            </iframe>
            """,
            height=280
        )
    court4, court5, court6 = st.columns(3)

    with court4:
        st.markdown("""
        <div class="card">
        <h3>High Court</h3>
        <p>High Court location for legal proceedings reference.</p>
        </div>
        """, unsafe_allow_html=True)

        st.components.v1.html("""
            <iframe 
            src="https://www.google.com/maps?q=Telangana%20High%20Court&output=embed"
            width="100%" height="260" style="border:0; border-radius:18px;">
            </iframe>
            """,
            height=280)

    with court5:
        st.markdown("""
        <div class="card">
        <h3>Nampally Court</h3>
        <p>Nampally court location information.</p>
        </div>
        """, unsafe_allow_html=True)

        st.components.v1.html("""
            <iframe 
            src="https://www.google.com/maps?q=Nampally%20Court%20Hyderabad&output=embed"
            width="100%" height="260" style="border:0; border-radius:18px;">
            </iframe>
            """, height=280)

    with court6:
        st.markdown("""
        <div class="card">
        <h3>LB Nagar Court</h3>
        <p>LB Nagar court location information.</p>
        </div>
        """, unsafe_allow_html=True)

        st.components.v1.html("""
            <iframe 
            src="https://www.google.com/maps?q=LB%20Nagar%20Court%20Hyderabad&output=embed"
            width="100%" height="260" style="border:0; border-radius:18px;">
            </iframe>
            """, height=280
        )    
# ---------------- ADMIN PAGE ----------------
# 
# 
if selected == T["admin"]:
    st.markdown(f'<div class="section-title">{T["admin_title"]}</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    password = st.text_input(T["admin_password"], type="password")

    if password == "Zayn":
        st.success(T["admin_success"])

        appointments = get_appointments()
        enquiries = get_enquiries()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(T["total_appointments"], len(appointments))

        with col2:
            st.metric(T["total_enquiries"], len(enquiries))

        st.subheader(T["appointment_requests"])
        if appointments:
            st.dataframe(pd.DataFrame(appointments), use_container_width=True)
        else:
            st.info(T["no_appointments"])

        st.subheader(T["enquiries"])
        if enquiries:
            st.dataframe(pd.DataFrame(enquiries), use_container_width=True)
        else:
            st.info(T["no_enquiries"])

    elif password:
        st.error(T["wrong_password"])


# ---------------- FOOTER ----------------
st.markdown(f"""
<div class="footer">
<b>{ADVOCATE_NAME}</b> | {EDUCATION} | {ADDRESS}<br>
{T["bar_council"]}: {BAR_COUNCIL} | {T["enrollment_number"]}: {ENROLLMENT_NO}<br>
{T["phone"]}: {PHONE} | {T["email"]}: {EMAIL}<br><br>
{T["footer"]}
</div>
""", unsafe_allow_html=True)