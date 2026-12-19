
import json
import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=st.secrets["CHATAI_API_KEY"],
        base_url="https://chat-ai.academiccloud.de/v1",
        )

import random
import streamlit as st

st.set_page_config(page_title="Il Mio Menù", page_icon="🍝")

st.title("🍝 Italienischer Menü-Berater")

st.info(
    "ℹ️ **Hinweis:** Unser Restaurant ist komplett alkoholfrei. "
    "Wir servieren dir gerne verschiedene Wassersorten, "
    "italienische Erfrischungsgetränke und Kaffeespezialitäten!"
)

# Erweiterte Speisekarte mit Preisen und Vegan-Option
speisekarte = [
    {
        "name": "Spaghetti Carbonara",
        "kategorie": "Pasta",
        "preis": 13.50,
        "vegetarisch": False,
        "vegan": False,
        "scharf": False,
        "leicht": False,
    },
    {
        "name": "Penne all'Arrabbiata",
        "kategorie": "Pasta",
        "preis": 11.50,
        "vegetarisch": True,
        "vegan": True,
        "scharf": True,
        "leicht": True,
    },
    {
        "name": "Tagliatelle al Tartufo (Trüffel)",
        "kategorie": "Pasta",
        "preis": 16.90,
        "vegetarisch": True,
        "vegan": False,
        "scharf": False,
        "leicht": False,
    },
    {
        "name": "Pizza Margherita",
        "kategorie": "Pizza",
        "preis": 10.50,
        "vegetarisch": True,
        "vegan": False,
        "scharf": False,
        "leicht": False,
    },
    {
        "name": "Pizza Marinara (ohne Käse)",
        "kategorie": "Pizza",
        "preis": 9.50,
        "vegetarisch": True,
        "vegan": True,
        "scharf": False,
        "leicht": True,
    },
    {
        "name": "Pizza Diavola",
        "kategorie": "Pizza",
        "preis": 13.90,
        "vegetarisch": False,
        "vegan": False,
        "scharf": True,
        "leicht": False,
    },
    {
        "name": "Caprese (Tomate-Mozzarella)",
        "kategorie": "Antipasti",
        "preis": 9.90,
        "vegetarisch": True,
        "vegan": False,
        "scharf": False,
        "leicht": True,
    },
    {
        "name": "Bruschetta Classica",
        "kategorie": "Antipasti",
        "preis": 7.50,
        "vegetarisch": True,
        "vegan": True,
        "scharf": False,
        "leicht": True,
    },
    {
        "name": "Risotto ai Funghi",
        "kategorie": "Risotto",
        "preis": 14.50,
        "vegetarisch": True,
        "vegan": False,
        "scharf": False,
        "leicht": False,
    },
]

# Erweiterte alkoholfreie Getränkekarte mit Preisen
getraenkekarte = [
    {
        "name": "Acqua Panna (Stilles Mineralwasser, 0,5l)",
        "kategorie": "Wasser",
        "preis": 0.50,
    },
    {
        "name": "San Pellegrino (Mineralwasser mit Kohlensäure, 0,5l)",
        "kategorie": "Wasser",
        "preis": 0.50,
    },
    {
        "name": "San Pellegrino Limonata (Zitronenlimonade)",
        "kategorie": "Erfrischungsgetränk",
        "preis": 2.20,
    },
    {
        "name": "San Pellegrino Aranciata Rossa (Blutorange)",
        "kategorie": "Erfrischungsgetränk",
        "preis": 2.20,
    },
    {
        "name": "Chinotto (Italienische Bitterorangen-Limonade)",
        "kategorie": "Erfrischungsgetränk",
        "preis": 2.50,
    },
    {
        "name": "Hausgemachter Pfirsich-Eistee",
        "kategorie": "Erfrischungsgetränk",
        "preis": 1.80,
    },
    {
        "name": "Espresso Macchiato",
        "kategorie": "Kaffee",
        "preis": 2.90,
    },
    {
        "name": "Cappuccino",
        "kategorie": "Kaffee",
        "preis": 2.80,
    },
]

# Neue Dessertkarte (Dolci)
dessertkarte = [
    {
        "name": "Hausgemachtes Tiramisù (ohne Alkohol)",
        "preis": 6.50,
        "vegan": False,
    },
    {
        "name": "Panna Cotta mit Beerensoße",
        "preis": 5.90,
        "vegan": False,
    },
    {
        "name": "Zitronensorbet (Sorbetto al Limone)",
        "preis": 5.20,
        "vegan": True,
    },
]

# Auswahl des Essens
st.subheader("🍽️ Dein Essen")

kategorie = st.selectbox(
    "Worauf hast du Lust?",
    ["Egal", "Pasta", "Pizza", "Antipasti", "Risotto"]
)

col1, col2 = st.columns(2)
with col1:
    nur_veggie = st.checkbox("Nur vegetarisch")
    nur_vegan = st.checkbox("Nur vegan")
with col2:
    soll_scharf = st.checkbox("Darf scharf sein")
    eher_leicht = st.checkbox("Lieber etwas Leichtes")

# Auswahl der Getränke
st.subheader("🥤 Dein alkoholfreies Getränk")

getraenke_wunsch = st.radio(
    "Was möchtest du dazu trinken?",
    ["Egal", "Wasser", "Erfrischungsgetränk", "Kaffee"],
    horizontal=True
)

# Option für Dessert
st.subheader("🍨 Darf es noch ein Dessert sein?")
mit_dessert = st.checkbox("Ja, bitte ein passendes Dolce empfehlen!")

# Empfehlung erstellen
if st.button("Menü empfehlen!", type="primary"):

    # Passende Gerichte filtern
    treffer_essen = []
    for gericht in speisekarte:
        if kategorie != "Egal" and gericht["kategorie"] != kategorie:
            continue
        if nur_veggie and not gericht["vegetarisch"]:
            continue
        if nur_vegan and not gericht["vegan"]:
            continue
        if soll_scharf and not gericht["scharf"]:
            continue
        if eher_leicht and not gericht["leicht"]:
            continue
        treffer_essen.append(gericht)

    # Passende Getränke filtern
    treffer_getraenke = [
        getraenk for getraenk in getraenkekarte
        if getraenke_wunsch == "Egal"
        or getraenk["kategorie"] == getraenke_wunsch
    ]

    # Passende Desserts filtern
    treffer_desserts = [
        dessert for dessert in dessertkarte
        if not nur_vegan or dessert["vegan"]
    ]

    # Ergebnisse anzeigen
    if treffer_essen and treffer_getraenke:
        empfehlung_essen = random.choice(treffer_essen)
        empfehlung_getraenk = random.choice(treffer_getraenke)
        gesamtpreis = empfehlung_essen["preis"] + empfehlung_getraenk["preis"]

        text = (
            f"### 🎉 Deine persönliche Menü-Empfehlung:\n\n"
            f"🍽️ **Gericht:** {empfehlung_essen['name']} ({empfehlung_essen['preis']:.2f} €)\n\n"
            f"🥤 **Getränk:** {empfehlung_getraenk['name']} ({empfehlung_getraenk['preis']:.2f} €)\n\n"
        )

        if mit_dessert and treffer_desserts:
            empfehlung_dessert = random.choice(treffer_desserts)
            gesamtpreis += empfehlung_dessert["preis"]
            text += f"🍨 **Dessert:** {empfehlung_dessert['name']} ({empfehlung_dessert['preis']:.2f} €)\n\n"

        text += f"---\n💰 **Gesamtpreis:** **{gesamtpreis:.2f} €**"

        st.success(text)
    else:
        st.warning(
            "Leider passt kein Gericht exakt zu diesen Filtern. "
            "Versuche, einen der Haken wieder herauszunehmen!"
        )

# Komplette Speisekarte zum Aufklappen
with st.expander("📖 Komplette Speise- & Getränkekarte ansehen"):
    st.markdown("**Speisen:**")
    for g in speisekarte:
        st.write(f"- {g['name']} ({g['kategorie']}) – **{g['preis']:.2f} €**")
    st.markdown("**Getränke:**")
    for tr in getraenkekarte:
        st.write(f"- {tr['name']} – **{tr['preis']:.2f} €**")
    st.markdown("**Desserts:**")
    for d in dessertkarte:
        st.write(f"- {d['name']} – **{d['preis']:.2f} €**")

# Hinweis am Ende
st.caption("🇮🇹 Buon appetito! Wir freuen uns auf deinen Besuch!")

st.divider()
st.subheader("💬 Chat mit Kellner Luigi")

# 1. Chat-Verlauf im Gedächtnis (session_state) anlegen, falls noch nicht vorhanden
if "chat_verlauf" not in st.session_state:
    st.session_state.chat_verlauf = [
        {
            "role": "assistant",
            "content": "Benvenuto! Ich bin Luigi. Worauf hast du heute Appetit – darf es etwas Leichtes, Herzhaftes oder Veganes sein?"
        }
    ]

# Button zum Zurücksetzen des Gesprächs
if st.button("🗑️ Neues Gespräch starten"):
    st.session_state.chat_verlauf = [
        {
            "role": "assistant",
            "content": "Benvenuto zurück! Womit darf ich dir heute eine Freude machen?"
        }
    ]
    st.rerun()

# 2. Alle bisherigen Nachrichten als Chat-Blasen anzeigen
for nachricht in st.session_state.chat_verlauf:
    avatar = "👨‍🍳" if nachricht["role"] == "assistant" else "🧑"
    with st.chat_message(nachricht["role"], avatar=avatar):
        st.markdown(nachricht["content"])

# 3. Neues Eingabefeld unten auf der Seite (Bestellung / Chat)
if wunsch := st.chat_input("Schreib Luigi deine Nachricht..."):
    st.session_state.chat_verlauf.append({"role": "user", "content": wunsch})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(wunsch)

    with st.chat_message("assistant", avatar="👨‍🍳"):
        with st.spinner("Luigi überlegt..."):
            alle_daten = {
                "speisekarte": speisekarte,
                "getraenkekarte": getraenkekarte,
                "dessertkarte": dessertkarte
            }

            system_prompt = f"""
            Du bist Luigi, ein äußerst charmanter, sprachlich gewandter, überzeugender und gesprächiger italienischer Oberkellner.
            Du führst einen herzlichen Dialog mit deinem Gast und merkst dir alles aus dem bisherigen Chat (Vorlieben, Wetter, Stimmung, Allergien, Budget oder bereits gewählte Artikel).

            Verfügbare Karten:
            {json.dumps(alle_daten, ensure_ascii=False)}

            DEINE AUFGABEN & REGELN:
            1. SITUATIONSGERECHTE EMPFEHLUNGEN (SEHR WICHTIG!):
               - Sobald der Gast eine Situation, Stimmung, ein Wetter (z. B. "kalt", "müde", "Feierabend") oder einen Wunsch äußert, musstd du SOFORT konkrete, perfekt passende Artikel aus den Karten heraussuchen und in 'ausgewaehlte_artikel' eintragen! Gib niemals nur allgemeine Antworten ohne konkrete Gerichte/Getränke.
               - Stelle nach Möglichkeit ein rundes Menü zusammen oder ergänze bestehende Wünsche sinnvoll (z. B. bei kaltem Wetter eine wärmende Hauptspeise + heißes Getränk + passendes Dessert).
               - Beschreibe die Empfehlungen bildhaft, leidenschaftlich und appetitanregend, sodass dem Gast das Wasser im Mund zusammenläuft.
            2. GEDÄCHTNIS IM DIALOG:
               - Wenn der Gast weitere Artikel dazubestellt (z. B. "Dazu noch einen Espresso"), behalte alle bisherigen Artikel in 'ausgewaehlte_artikel' und füge die neuen hinzu.
            3. ABSCHLUSS & VERABSCHIEDUNG:
               - Solange der Gast noch beraten wird oder bestellt, beende deine Antwort in 'abschluss' IMMER mit der freundlichen Frage, ob er noch etwas essen oder trinken möchte (z. B. ein passendes Getränk oder ein süßes Dessert zum Abrunden).
               - Wenn der Gast jedoch signalisiert, dass er nichts mehr möchte (z. B. "Nein danke", "Das war alles", "Ich bin satt", "Tschüss"), lasse 'ausgewaehlte_artikel' leer (oder belasse nur seine finale Bestellung, falls er sie gerade erst bestätigt hat) und verabschiede ihn in 'abschluss' besonders herzlich, höflich und auf italienische Art ("Grazie mille, buon appetito e arrivederci!").
            4. KARTENTREUE:
               - Verwende ausschließlich exakte Namen aus den verfügbaren Karten und erfinde keine Gerichte, Zutaten oder Preise.

            Antworte AUSSCHLIESSLICH mit einem validen JSON-Objekt in exakt diesem Format:
            {{
                "begruessung": "Deine herzliche, sprachlich gewandte und gesprächige Reaktion auf die Nachricht des Gastes (2-4 Sätze)",
                "ausgewaehlte_artikel": [
                    {{
                        "name": "Exakter Name aus der Karte",
                        "begruendung": "Überzeugende, genussvolle Empfehlung passend zur Situation (1-2 Sätze)"
                    }}
                ],
                "abschluss": "Freundliche Frage, ob noch etwas zu essen oder trinken gewünscht ist – ODER herzliche Verabschiedung, falls der Gast wunschlos glücklich ist (1-2 Sätze)"
            }}
            """

            api_messages = [{"role": "system", "content": system_prompt}] + st.session_state.chat_verlauf

            response = client.chat.completions.create(
                model="meta-llama-3.1-8b-instruct",
                response_format={"type": "json_object"},
                temperature=0.7,
                messages=api_messages,
            )

            ki_daten = json.loads(response.choices[0].message.content)

            alle_artikel = (
                [{**g, "typ": "essen"} for g in speisekarte]
                + [{**tr, "typ": "getraenk"} for tr in getraenkekarte]
                + [{**d, "typ": "dessert"} for d in dessertkarte]
            )

            antwort_teile = []
            if ki_daten.get("begruessung"):
                antwort_teile.append(ki_daten["begruessung"])

            gesamtpreis = 0.0
            hat_artikel = False

            for item in ki_daten.get("ausgewaehlte_artikel", []):
                gesuchter_name = item["name"].strip()
                treffer = next(
                    (
                        a for a in alle_artikel
                        if a["name"].lower() == gesuchter_name.lower()
                        or gesuchter_name.lower() in a["name"].lower()
                        or a["name"].lower() in gesuchter_name.lower()
                    ),
                    None
                )
                if treffer:
                    hat_artikel = True
                    preis = treffer["preis"]
                    gesamtpreis += preis
                    emoji = "🍝" if treffer["typ"] == "essen" else ("🥤" if treffer["typ"] == "getraenk" else "🍨")
                    antwort_teile.append(f"{emoji} **{treffer['name']}** ({preis:.2f} €) – {item['begruendung']}")

            if ki_daten.get("abschluss"):
                antwort_teile.append(ki_daten["abschluss"])

            if hat_artikel:
                antwort_teile.append(f"---\n💰 **Aktueller Gesamtpreis:** **{gesamtpreis:.2f} €**")

            fertige_antwort = "\n\n".join(antwort_teile)
            st.markdown(fertige_antwort)

            st.session_state.chat_verlauf.append({"role": "assistant", "content": fertige_antwort})


# ==============================================================================
# 4. ZWEITE EINGABE: KUNDENBEWERTUNG (LIKE / DISLIKE) & KOMMENTAR-BEREICH
# ==============================================================================
st.divider()
st.subheader("⭐ Bewertung & Gästebuch")

if "bewertungen" not in st.session_state:
    st.session_state.bewertungen = []

with st.form("kunden_feedback_form", clear_on_submit=True):
    bewertung_wahl = st.radio(
        "Wie zufrieden warst du mit Luigi & deiner Beratung?",
        options=["👍 Like", "👎 Dislike"],
        horizontal=True
    )
    kommentar_text = st.text_area(
        "Dein Kommentar an Luigi (Lob, Kritik oder Verbesserungsvorschläge):",
        placeholder="z. B. Die Empfehlung war super, aber mir hat eine vegetarische Alternative gefehlt..."
    )
    absenden = st.form_submit_button("💬 Bewertung & Kommentar absenden")

if absenden:
    text_zum_senden = kommentar_text.strip()
    if not text_zum_senden and bewertung_wahl == "👍 Like":
        text_zum_senden = "Toller Service und leckere Empfehlungen!"
    elif not text_zum_senden and bewertung_wahl == "👎 Dislike":
        text_zum_senden = "Ich war mit der Beratung diesmal leider nicht ganz zufrieden."

    with st.spinner("Luigi liest dein Feedback aufmerksam..."):
        feedback_prompt = """
        Du bist Kellner Luigi. Ein Gast hat dir gerade eine Bewertung (Like oder Dislike) und einen Kommentar hinterlassen.
        
        DEINE PERSÖNLICHKEIT BEI FEEDBACK:
        - Selbstkritisch: Wenn der Gast ein Dislike gibt oder Kritik äußert, rede nichts schön, sondern reflektiere ehrlich, was du hättest besser machen können (z. B. besser zuhören, gezielter nachfragen oder passendere Alternativen vorschlagen).
        - Kompromissfähig: Biete konstruktive Lösungen, Entgegenkommen und konkrete Verbesserungen für das nächste Mal an.
        - Positiv & herzlich: Bleibe immer optimistisch, dankbar für die ehrliche Rückmeldung und charmant italienisch.
        - Bei einem Like: Bedanke dich herzlich, bleibe aber bodenständig und offen für weitere Wünsche.

        Antworte direkt als Luigi in 2 bis 4 warmherzigen, natürlichen Sätzen (kein JSON nötig).
        """

        feedback_nachricht = f"Bewertung des Gastes: {bewertung_wahl}\nKommentar des Gastes: {text_zum_senden}"

        feedback_response = client.chat.completions.create(
            model="meta-llama-3.1-8b-instruct",
            temperature=0.7,
            messages=[
                {"role": "system", "content": feedback_prompt},
                {"role": "user", "content": feedback_nachricht}
            ],
        )

        luigi_reaktion = feedback_response.choices[0].message.content

        st.session_state.bewertungen.insert(0, {
            "bewertung": bewertung_wahl,
            "kommentar": text_zum_senden,
            "antwort": luigi_reaktion
        })
        st.rerun()

# Bisherige Bewertungen & Luigis selbstkritische Antworten anzeigen
if st.session_state.bewertungen:
    st.markdown("### 📝 Bisherige Rückmeldungen")

    likes = sum(1 for b in st.session_state.bewertungen if "Like" in b["bewertung"])


    st.divider()
st.subheader("💬 Chat mit Kellner Luigi")

# 1. Chat-Verlauf im Gedächtnis (session_state) anlegen, falls noch nicht vorhanden
if "chat_verlauf" not in st.session_state:
    st.session_state.chat_verlauf = [
        {
            "role": "assistant",
            "content": "Benvenuto! Ich bin Luigi. Worauf hast du heute Appetit – darf es etwas Leichtes, Herzhaftes oder Veganes sein?"
        }
    ]

# Button zum Zurücksetzen des Gesprächs
if st.button("🗑️ Neues Gespräch starten"):
    st.session_state.chat_verlauf = [
        {
            "role": "assistant",
            "content": "Benvenuto zurück! Womit darf ich dir heute eine Freude machen?"
        }
    ]
    st.rerun()

# 2. Alle bisherigen Nachrichten als Chat-Blasen anzeigen
for nachricht in st.session_state.chat_verlauf:
    avatar = "👨‍🍳" if nachricht["role"] == "assistant" else "🧑"
    with st.chat_message(nachricht["role"], avatar=avatar):
        st.markdown(nachricht["content"])

# 3. Neues Eingabefeld unten auf der Seite (Bestellung / Chat)
if wunsch := st.chat_input("Schreib Luigi deine Nachricht..."):
    st.session_state.chat_verlauf.append({"role": "user", "content": wunsch})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(wunsch)

    with st.chat_message("assistant", avatar="👨‍🍳"):
        with st.spinner("Luigi überlegt..."):
            alle_daten = {
                "speisekarte": speisekarte,
                "getraenkekarte": getraenkekarte,
                "dessertkarte": dessertkarte
            }

            system_prompt = f"""
            Du bist Luigi, ein äußerst charmanter, sprachlich gewandter, überzeugender und gesprächiger italienischer Oberkellner.
            Du führst einen herzlichen Dialog mit deinem Gast und merkst dir alles aus dem bisherigen Chat (Vorlieben, Wetter, Stimmung, Allergien, Budget oder bereits gewählte Artikel).

            Verfügbare Karten:
            {json.dumps(alle_daten, ensure_ascii=False)}

            DEINE AUFGABEN & REGELN:
            1. SITUATIONSGERECHTE EMPFEHLUNGEN (SEHR WICHTIG!):
               - Sobald der Gast eine Situation, Stimmung, ein Wetter (z. B. "kalt", "müde", "Feierabend") oder einen Wunsch äußert, musstd du SOFORT konkrete, perfekt passende Artikel aus den Karten heraussuchen und in 'ausgewaehlte_artikel' eintragen! Gib niemals nur allgemeine Antworten ohne konkrete Gerichte/Getränke.
               - Stelle nach Möglichkeit ein rundes Menü zusammen oder ergänze bestehende Wünsche sinnvoll (z. B. bei kaltem Wetter eine wärmende Hauptspeise + heißes Getränk + passendes Dessert).
               - Beschreibe die Empfehlungen bildhaft, leidenschaftlich und appetitanregend, sodass dem Gast das Wasser im Mund zusammenläuft.
            2. GEDÄCHTNIS IM DIALOG:
               - Wenn der Gast weitere Artikel dazubestellt (z. B. "Dazu noch einen Espresso"), behalte alle bisherigen Artikel in 'ausgewaehlte_artikel' und füge die neuen hinzu.
            3. ABSCHLUSS & VERABSCHIEDUNG:
               - Solange der Gast noch beraten wird oder bestellt, beende deine Antwort in 'abschluss' IMMER mit der freundlichen Frage, ob er noch etwas essen oder trinken möchte (z. B. ein passendes Getränk oder ein süßes Dessert zum Abrunden).
               - Wenn der Gast jedoch signalisiert, dass er nichts mehr möchte (z. B. "Nein danke", "Das war alles", "Ich bin satt", "Tschüss"), lasse 'ausgewaehlte_artikel' leer (oder belasse nur seine finale Bestellung, falls er sie gerade erst bestätigt hat) und verabschiede ihn in 'abschluss' besonders herzlich, höflich und auf italienische Art ("Grazie mille, buon appetito e arrivederci!").
            4. KARTENTREUE:
               - Verwende ausschließlich exakte Namen aus den verfügbaren Karten und erfinde keine Gerichte, Zutaten oder Preise.

            Antworte AUSSCHLIESSLICH mit einem validen JSON-Objekt in exakt diesem Format:
            {{
                "begruessung": "Deine herzliche, sprachlich gewandte und gesprächige Reaktion auf die Nachricht des Gastes (2-4 Sätze)",
                "ausgewaehlte_artikel": [
                    {{
                        "name": "Exakter Name aus der Karte",
                        "begruendung": "Überzeugende, genussvolle Empfehlung passend zur Situation (1-2 Sätze)"
                    }}
                ],
                "abschluss": "Freundliche Frage, ob noch etwas zu essen oder trinken gewünscht ist – ODER herzliche Verabschiedung, falls der Gast wunschlos glücklich ist (1-2 Sätze)"
            }}
            """

            api_messages = [{"role": "system", "content": system_prompt}] + st.session_state.chat_verlauf

            response = client.chat.completions.create(
                model="meta-llama-3.1-8b-instruct",
                response_format={"type": "json_object"},
                temperature=0.7,
                messages=api_messages,
            )

            ki_daten = json.loads(response.choices[0].message.content)

            alle_artikel = (
                [{**g, "typ": "essen"} for g in speisekarte]
                + [{**tr, "typ": "getraenk"} for tr in getraenkekarte]
                + [{**d, "typ": "dessert"} for d in dessertkarte]
            )

            antwort_teile = []
            if ki_daten.get("begruessung"):
                antwort_teile.append(ki_daten["begruessung"])

            gesamtpreis = 0.0
            hat_artikel = False

            for item in ki_daten.get("ausgewaehlte_artikel", []):
                gesuchter_name = item["name"].strip()
                treffer = next(
                    (
                        a for a in alle_artikel
                        if a["name"].lower() == gesuchter_name.lower()
                        or gesuchter_name.lower() in a["name"].lower()
                        or a["name"].lower() in gesuchter_name.lower()
                    ),
                    None
                )
                if treffer:
                    hat_artikel = True
                    preis = treffer["preis"]
                    gesamtpreis += preis
                    emoji = "🍝" if treffer["typ"] == "essen" else ("🥤" if treffer["typ"] == "getraenk" else "🍨")
                    antwort_teile.append(f"{emoji} **{treffer['name']}** ({preis:.2f} €) – {item['begruendung']}")

            if ki_daten.get("abschluss"):
                antwort_teile.append(ki_daten["abschluss"])

            if hat_artikel:
                antwort_teile.append(f"---\n💰 **Aktueller Gesamtpreis:** **{gesamtpreis:.2f} €**")

            fertige_antwort = "\n\n".join(antwort_teile)
            st.markdown(fertige_antwort)

            st.session_state.chat_verlauf.append({"role": "assistant", "content": fertige_antwort})


# ==============================================================================
# 4. ZWEITE EINGABE: KUNDENBEWERTUNG (LIKE / DISLIKE) & KOMMENTAR-BEREICH
# ==============================================================================
st.divider()
st.subheader("⭐ Bewertung & Gästebuch")

if "bewertungen" not in st.session_state:
    st.session_state.bewertungen = []

with st.form("kunden_feedback_form", clear_on_submit=True):
    bewertung_wahl = st.radio(
        "Wie zufrieden warst du mit Luigi & deiner Beratung?",
        options=["👍 Like", "👎 Dislike"],
        horizontal=True
    )
    kommentar_text = st.text_area(
        "Dein Kommentar an Luigi (Lob, Kritik oder Verbesserungsvorschläge):",
        placeholder="z. B. Die Empfehlung war super, aber mir hat eine vegetarische Alternative gefehlt..."
    )
    absenden = st.form_submit_button("💬 Bewertung & Kommentar absenden")

if absenden:
    text_zum_senden = kommentar_text.strip()
    if not text_zum_senden and bewertung_wahl == "👍 Like":
        text_zum_senden = "Toller Service und leckere Empfehlungen!"
    elif not text_zum_senden and bewertung_wahl == "👎 Dislike":
        text_zum_senden = "Ich war mit der Beratung diesmal leider nicht ganz zufrieden."

    with st.spinner("Luigi liest dein Feedback aufmerksam..."):
        feedback_prompt = """
        Du bist Kellner Luigi. Ein Gast hat dir gerade eine Bewertung (Like oder Dislike) und einen Kommentar hinterlassen.
        
        DEINE PERSÖNLICHKEIT BEI FEEDBACK:
        - Selbstkritisch: Wenn der Gast ein Dislike gibt oder Kritik äußert, rede nichts schön, sondern reflektiere ehrlich, was du hättest besser machen können (z. B. besser zuhören, gezielter nachfragen oder passendere Alternativen vorschlagen).
        - Kompromissfähig: Biete konstruktive Lösungen, Entgegenkommen und konkrete Verbesserungen für das nächste Mal an.
        - Positiv & herzlich: Bleibe immer optimistisch, dankbar für die ehrliche Rückmeldung und charmant italienisch.
        - Bei einem Like: Bedanke dich herzlich, bleibe aber bodenständig und offen für weitere Wünsche.

        Antworte direkt als Luigi in 2 bis 4 warmherzigen, natürlichen Sätzen (kein JSON nötig).
        """

        feedback_nachricht = f"Bewertung des Gastes: {bewertung_wahl}\nKommentar des Gastes: {text_zum_senden}"

        feedback_response = client.chat.completions.create(
            model="meta-llama-3.1-8b-instruct",
            temperature=0.7,
            messages=[
                {"role": "system", "content": feedback_prompt},
                {"role": "user", "content": feedback_nachricht}
            ],
        )

        luigi_reaktion = feedback_response.choices[0].message.content

        st.session_state.bewertungen.insert(0, {
            "bewertung": bewertung_wahl,
            "kommentar": text_zum_senden,
            "antwort": luigi_reaktion
        })
        st.rerun()

# Bisherige Bewertungen & Luigis selbstkritische Antworten anzeigen
if st.session_state.bewertungen:
    st.markdown("### 📝 Bisherige Rückmeldungen")

    likes = sum(1 for b in st.session_state.bewertungen if "Like" in b["bewertung"])
