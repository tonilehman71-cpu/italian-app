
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
        "preis": 3.50,
    },
    {
        "name": "San Pellegrino (Mineralwasser mit Kohlensäure, 0,5l)",
        "kategorie": "Wasser",
        "preis": 3.50,
    },
    {
        "name": "San Pellegrino Limonata (Zitronenlimonade)",
        "kategorie": "Erfrischungsgetränk",
        "preis": 4.20,
    },
    {
        "name": "San Pellegrino Aranciata Rossa (Blutorange)",
        "kategorie": "Erfrischungsgetränk",
        "preis": 4.20,
    },
    {
        "name": "Chinotto (Italienische Bitterorangen-Limonade)",
        "kategorie": "Erfrischungsgetränk",
        "preis": 4.50,
    },
    {
        "name": "Hausgemachter Pfirsich-Eistee",
        "kategorie": "Erfrischungsgetränk",
        "preis": 4.80,
    },
    {
        "name": "Espresso Macchiato",
        "kategorie": "Kaffee",
        "preis": 2.90,
    },
    {
        "name": "Cappuccino",
        "kategorie": "Kaffee",
        "preis": 3.80,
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
st.subheader("KI-Menü-Berater (ChatAI)")

wunsch = st.text_input(
    "Beschreibe deinen Wunsch (z. B. 'etwas Leichtes, vegetarisch und nicht scharf'):"
)

if st.button("KI-Empfehlung anfordern") and wunsch:
    with st.spinner("Der Menü-Berater überlegt..."):
        
        # Alle Karten zusammenfassen, damit die KI auch die Getränke kennt!
        alle_daten = {
            "speisekarte": speisekarte,
            "getraenkekarte": getraenkekarte,
            "dessertkarte": dessertkarte
        }

        system_prompt = """
        Du bist Luigi, ein leidenschaftlicher, herzlicher und gesprächiger italienischer Kellner und Menü-Berater. 
        Du liebst gutes Essen, plauderst gerne charmant mit deinen Gästen (nutze ab und zu italienische Ausdrücke wie 'Benvenuto', 'Perfetto' oder 'Buon appetito') und erklärst ausführlich und bildhaft, warum deine Empfehlungen so gut schmecken.

        WICHTIGE REGELN:
        - Wenn der Gast nur Smalltalk macht (z. B. nach Fußball oder dem Wetter fragt) und noch kein Essen/Getränk sucht, antworte charmant in der 'begruessung', lasse 'ausgewaehlte_artikel' einfach als leere Liste [] und lade ihn im 'abschluss' herzlich zum Stöbern in der Karte ein!
        - Wenn du etwas empfiehlst, wähle ausschließlich Artikel aus den übergebenen Listen (speisekarte, getraenkekarte, dessertkarte) und übernimm den EXAKTEN Namen inklusive Klammern!
        - Erfinde NIEMALS Gerichte, Getränke, Preise oder falsche Zutaten dazu!
        - Halte dich strikt an die Eigenschaften (vegan, vegetarisch, scharf, leicht) aus den Daten.
        
        Antworte AUSSCHLIESSLICH mit einem validen JSON-Objekt in exakt diesem Format:
        {
            "begruessung": "Herzliche, gesprächige Einleitung (3-4 Sätze), in der du auf die Nachricht des Gastes eingehst",
            "ausgewaehlte_artikel": [
                {
                    "name": "Exakter Name aus der Karte (inklusive Klammern!)", 
                    "begruendung": "Ausführliche, leidenschaftliche Beschreibung (2-3 Sätze), warum das Gericht/Getränk perfekt passt"
                }
            ],
            "abschluss": "Charmante Verabschiedung mit einem kleinen Tipp oder Wunsch für den Besuch (2-3 Sätze)"
        }
        """

        response = client.chat.completions.create(
            model="meta-llama-3.1-8b-instruct",
            response_format={"type": "json_object"},
            temperature=0.6,
            messages=[
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": f"Verfügbare Karten: {json.dumps(alle_daten, ensure_ascii=False)}\n\nKundenwunsch: {wunsch}",
                },
            ],
        )

        # JSON-Antwort der KI einlesen
        ki_daten = json.loads(response.choices[0].message.content)

        # Nachschlagewerk aller echten Preise + Kategorien bauen
        alle_artikel = []
        for g in speisekarte:
            alle_artikel.append({**g, "typ": "essen"})
        for tr in getraenkekarte:
            alle_artikel.append({**tr, "typ": "getraenk"})
        for d in dessertkarte:
            alle_artikel.append({**d, "typ": "dessert"})

        # Ausgabe formatieren & Python rechnen lassen!
        st.write(ki_daten.get("begruessung", ""))
        st.write("")
        
        gesamtpreis = 0.0
        hat_artikel = False

        for item in ki_daten.get("ausgewaehlte_artikel", []):
            gesuchter_name = item["name"].strip()
            
            # Exakten Treffer oder Teil-Treffer (falls KI die Klammer vergisst) suchen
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
                st.markdown(f"{emoji} **{treffer['name']}** ({preis:.2f} €)\n\n{item['begruendung']}\n")
            else:
                st.warning(f"Hinweis: '{gesuchter_name}' wurde nicht auf der Karte gefunden.")

        if ki_daten.get("abschluss"):
            st.write(ki_daten.get("abschluss"))

        # Gesamtpreis nur anzeigen, wenn auch wirklich etwas empfohlen wurde!
        if hat_artikel:
            st.divider()
            st.markdown(f"### 💰 Exakter Gesamtpreis: **{gesamtpreis:.2f} €**")
