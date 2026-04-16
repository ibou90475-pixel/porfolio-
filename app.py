import streamlit 

streamlit.title("welcome to our app")
streamlit.header("titre d'un section")
streamlit.subheader("titre d'un sous-section")
streamlit.write(" geospaciale")
streamlit.markdown("""voici les etapes pour creer
* etape1
* etap2""")
streamlit.button("envoyer")
streamlit.button("supprimer")
streamlit.radio("votre genre",["homme","femme"])
streamlit.selectbox("votre choix",["topographie","SIG","teledetection","cartographie"])
streamlit.multiselect("votre choix",["python","SIG","teledetection","cartographie"])

streamlit.header("Barre") 
streamlit.info("infomation")
streamlit.success("reussite")
streamlit.warning("attention")
streamlit.error("error")

streamlit.text_input("Nom")
streamlit.number_input("Age")
streamlit.date_input("Date")
streamlit.time_input("heure")
streamlit.text_area("commentaire")
streamlit.image("photo.jpeg")
streamlit.audio("audio.m4a")
streamlit.balloons()

with streamlit.sidebar:
    streamlit.header("Barre")
    streamlit.info("infomation")
    streamlit.success("reussite")
    streamlit.warning("attention")
    streamlit.error("error")

    streamlit.info("infomation")
    streamlit.success("reussite")
    streamlit.warning("attention")
    streamlit.error("error")

