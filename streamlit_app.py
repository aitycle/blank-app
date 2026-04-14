import streamlit as st
from datetime import date, datetime

st.set_page_config(
    page_title="CBR Keuring Groep 1 – Niet-Specialistisch",
    page_icon="🏥",
    layout="wide",
)

# ── Session state init ────────────────────────────────────────────────────────
DEFAULTS: dict = {
    # Administratief
    "naam": "",
    "geboortedatum": date(1970, 1, 1),
    "zaaknummer": "",
    "zd_code": "",
    "verwijzing": "",
    "aandoening": "",
    # Anamnese
    "reden_verwijzing": "",
    "sinds_wanneer": "",
    "behandeling": "",
    "specialist": "Nee",
    "laatste_exacerbatie": "",
    "actuele_klachten": "",
    "functionele_impact": "",
    "medicatie": "",
    "bijwerkingen": "",
    "flauwvallen_etc": "Nee",
    "flauwvallen_toelichting": "",
    "alcohol_drugs": "Niet relevant",
    "alcohol_drugs_toelichting": "",
    "werk_rijbelasting": "",
    "ongelukken": "Nee",
    "ongelukken_toelichting": "",
    # Video-observatie
    "contact": "Goed",
    "inzicht": "Adequaat",
    "reactiesnelheid": "Normaal",
    "grove_motoriek": "Ongestoord",
    "spraak_taal": "Normaal",
    "belastbaarheid": "Goed",
    "observatie_opmerkingen": "",
    # Documentcheck
    "verwijsbrief_gezien": False,
    "zd_code_gezien": False,
    "spec_brieven": False,
    "medicatieoverzicht": False,
    "doc_opmerkingen": "",
    # Beslisboom flags (B)
    "twijfel_visus": False,
    "twijfel_neuro": False,
    "twijfel_mobiliteit": False,
    "twijfel_syncope": False,
    "twijfel_cognitie": False,
    "twijfel_cardio": False,
    "twijfel_diabetes": False,
    "cbr_specialist_vereist": False,
    "bevindingen_boven_niveau": False,
}

for key, val in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = val

# ── Header ────────────────────────────────────────────────────────────────────
st.title("CBR Groep 1 / Niet-Specialistische Keurend-Artskeuring")
st.caption(
    "Workflow voor aanvullende keuringen na Gezondheidsverklaring — "
    "diabetes, hart-vaatziekten, interne aandoeningen e.a."
)
st.divider()

tab_a, tab_b, tab_c = st.tabs(
    ["A · Video-intake", "B · Beslisboom", "C · Concept-output / Samenvatting"]
)

# ═════════════════════════════════════════════════════════════════════════════
# TAB A — VIDEO-INTAKE
# ═════════════════════════════════════════════════════════════════════════════
with tab_a:
    st.header("A. Video-intake format")

    # ── 1. Administratief ────────────────────────────────────────────────────
    with st.expander("1 · Administratief", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.session_state.naam = st.text_input(
                "Naam patiënt", value=st.session_state.naam
            )
            st.session_state.geboortedatum = st.date_input(
                "Geboortedatum",
                value=st.session_state.geboortedatum,
                min_value=date(1900, 1, 1),
                max_value=date.today(),
            )
            st.session_state.zaaknummer = st.text_input(
                "CBR-zaaknummer", value=st.session_state.zaaknummer
            )
        with col2:
            st.session_state.zd_code = st.text_input(
                "ZD-code (per verwijzing)", value=st.session_state.zd_code
            )
            st.session_state.verwijzing = st.text_input(
                "Welke verwijzing staat in de CBR-brief?",
                value=st.session_state.verwijzing,
                placeholder="bijv. aanvullende vragenlijst diabetes",
            )
            st.session_state.aandoening = st.text_input(
                "Welke aandoening / vraaglijst betreft het?",
                value=st.session_state.aandoening,
                placeholder="bijv. Diabetes mellitus type 2",
            )

    # ── 2. Anamnese ──────────────────────────────────────────────────────────
    with st.expander("2 · Anamnese gericht op verwijsvraag", expanded=True):
        st.session_state.reden_verwijzing = st.text_area(
            "Reden verwijzing volgens CBR-brief",
            value=st.session_state.reden_verwijzing,
            height=80,
        )

        col1, col2 = st.columns(2)
        with col1:
            st.session_state.sinds_wanneer = st.text_input(
                "Sinds wanneer aandoening?",
                value=st.session_state.sinds_wanneer,
                placeholder="bijv. 2018",
            )
            st.session_state.behandeling = st.text_area(
                "Huidige behandeling",
                value=st.session_state.behandeling,
                height=80,
            )
            st.session_state.specialist = st.radio(
                "Specialist betrokken?",
                ["Nee", "Ja"],
                index=["Nee", "Ja"].index(st.session_state.specialist),
                horizontal=True,
            )
            st.session_state.laatste_exacerbatie = st.text_input(
                "Laatste exacerbatie / opname",
                value=st.session_state.laatste_exacerbatie,
                placeholder="datum of 'geen'",
            )
        with col2:
            st.session_state.actuele_klachten = st.text_area(
                "Actuele klachten",
                value=st.session_state.actuele_klachten,
                height=80,
            )
            st.session_state.functionele_impact = st.text_area(
                "Functionele impact op rijden",
                value=st.session_state.functionele_impact,
                height=80,
            )

        st.session_state.medicatie = st.text_area(
            "Medicatie",
            value=st.session_state.medicatie,
            height=70,
        )
        st.session_state.bijwerkingen = st.text_input(
            "Bijwerkingen relevant voor rijveiligheid",
            value=st.session_state.bijwerkingen,
        )

        st.markdown("**Rijveiligheidsrisico's**")
        col3, col4 = st.columns(2)
        with col3:
            st.session_state.flauwvallen_etc = st.radio(
                "Flauwvallen, insulten, hypo's, duizeligheid, visusproblemen, vermoeidheid/slaperigheid?",
                ["Nee", "Ja"],
                index=["Nee", "Ja"].index(st.session_state.flauwvallen_etc),
                horizontal=True,
            )
            if st.session_state.flauwvallen_etc == "Ja":
                st.session_state.flauwvallen_toelichting = st.text_area(
                    "Toelichting",
                    value=st.session_state.flauwvallen_toelichting,
                    height=70,
                    key="flauwvallen_toelichting_input",
                )
        with col4:
            st.session_state.alcohol_drugs = st.radio(
                "Alcohol / drugs (voor zover relevant)",
                ["Niet relevant", "Relevant – zie toelichting"],
                index=["Niet relevant", "Relevant – zie toelichting"].index(
                    st.session_state.alcohol_drugs
                ),
            )
            if st.session_state.alcohol_drugs != "Niet relevant":
                st.session_state.alcohol_drugs_toelichting = st.text_input(
                    "Toelichting alcohol/drugs",
                    value=st.session_state.alcohol_drugs_toelichting,
                )

        st.session_state.werk_rijbelasting = st.text_input(
            "Werk en rijbelasting (beroep, km/jaar, type rijden)",
            value=st.session_state.werk_rijbelasting,
        )
        st.session_state.ongelukken = st.radio(
            "Ongevallen / near misses?",
            ["Nee", "Ja"],
            index=["Nee", "Ja"].index(st.session_state.ongelukken),
            horizontal=True,
        )
        if st.session_state.ongelukken == "Ja":
            st.session_state.ongelukken_toelichting = st.text_area(
                "Toelichting Ongelukken/near misses",
                value=st.session_state.ongelukken_toelichting,
                height=70,
            )

    # ── 3. Video-observatie ──────────────────────────────────────────────────
    with st.expander("3 · Video-observatie", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.session_state.contact = st.selectbox(
                "Contact",
                ["Goed", "Matig", "Slecht", "Niet te beoordelen"],
                index=["Goed", "Matig", "Slecht", "Niet te beoordelen"].index(
                    st.session_state.contact
                ),
            )
            st.session_state.inzicht = st.selectbox(
                "Inzicht in eigen situatie",
                ["Adequaat", "Beperkt", "Afwezig", "Niet te beoordelen"],
                index=["Adequaat", "Beperkt", "Afwezig", "Niet te beoordelen"].index(
                    st.session_state.inzicht
                ),
            )
        with col2:
            st.session_state.reactiesnelheid = st.selectbox(
                "Snelheid van reageren",
                ["Normaal", "Vertraagd", "Sterk vertraagd", "Niet te beoordelen"],
                index=[
                    "Normaal",
                    "Vertraagd",
                    "Sterk vertraagd",
                    "Niet te beoordelen",
                ].index(st.session_state.reactiesnelheid),
            )
            st.session_state.grove_motoriek = st.selectbox(
                "Grove motoriek",
                ["Ongestoord", "Licht gestoord", "Duidelijk gestoord", "Niet te beoordelen"],
                index=[
                    "Ongestoord",
                    "Licht gestoord",
                    "Duidelijk gestoord",
                    "Niet te beoordelen",
                ].index(st.session_state.grove_motoriek),
            )
        with col3:
            st.session_state.spraak_taal = st.selectbox(
                "Spraak / taal",
                ["Normaal", "Dysartrie", "Afasie", "Niet te beoordelen"],
                index=["Normaal", "Dysartrie", "Afasie", "Niet te beoordelen"].index(
                    st.session_state.spraak_taal
                ),
            )
            st.session_state.belastbaarheid = st.selectbox(
                "Belastbaarheid tijdens gesprek",
                ["Goed", "Matig", "Beperkt", "Niet te beoordelen"],
                index=["Goed", "Matig", "Beperkt", "Niet te beoordelen"].index(
                    st.session_state.belastbaarheid
                ),
            )
        st.session_state.observatie_opmerkingen = st.text_area(
            "Overige observaties / opmerkingen",
            value=st.session_state.observatie_opmerkingen,
            height=80,
        )

    # ── 4. Documentcheck ────────────────────────────────────────────────────
    with st.expander("4 · Documentcheck", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.session_state.verwijsbrief_gezien = st.checkbox(
                "Verwijsbrief gezien", value=st.session_state.verwijsbrief_gezien
            )
            st.session_state.zd_code_gezien = st.checkbox(
                "ZD-code gezien", value=st.session_state.zd_code_gezien
            )
        with col2:
            st.session_state.spec_brieven = st.checkbox(
                "Relevante specialistische brieven aanwezig",
                value=st.session_state.spec_brieven,
            )
            st.session_state.medicatieoverzicht = st.checkbox(
                "Medicatieoverzicht aanwezig",
                value=st.session_state.medicatieoverzicht,
            )
        st.session_state.doc_opmerkingen = st.text_input(
            "Opmerkingen ontbrekende documentatie",
            value=st.session_state.doc_opmerkingen,
        )

# ═════════════════════════════════════════════════════════════════════════════
# TAB B — BESLISBOOM
# ═════════════════════════════════════════════════════════════════════════════
with tab_b:
    st.header("B. Beslisboom na video-intake")
    st.info(
        "Vink de punten aan waarover twijfel bestaat na de video-intake. "
        "De beslisboom leidt u naar het geadviseerde vervolgtraject."
    )

    st.subheader("Twijfelpunten fysiek consult")
    st.caption(
        "Aanvinken indien het betreffende domein objectivering via fysiek consult vereist."
    )

    col1, col2 = st.columns(2)
    with col1:
        st.session_state.twijfel_visus = st.checkbox(
            "Visus", value=st.session_state.twijfel_visus
        )
        st.session_state.twijfel_neuro = st.checkbox(
            "Neurologische uitval", value=st.session_state.twijfel_neuro
        )
        st.session_state.twijfel_mobiliteit = st.checkbox(
            "Mobiliteit", value=st.session_state.twijfel_mobiliteit
        )
        st.session_state.twijfel_syncope = st.checkbox(
            "Syncope / collaps-achtergrond", value=st.session_state.twijfel_syncope
        )
    with col2:
        st.session_state.twijfel_cognitie = st.checkbox(
            "Cognitie / psyche", value=st.session_state.twijfel_cognitie
        )
        st.session_state.twijfel_cardio = st.checkbox(
            "Cardiovasculaire belastbaarheid",
            value=st.session_state.twijfel_cardio,
        )
        st.session_state.twijfel_diabetes = st.checkbox(
            "Diabetescontrole – objectivering nodig",
            value=st.session_state.twijfel_diabetes,
        )

    st.divider()
    st.subheader("Specialistisch traject")
    col3, col4 = st.columns(2)
    with col3:
        st.session_state.cbr_specialist_vereist = st.checkbox(
            "CBR-brief noemt expliciet een specialist",
            value=st.session_state.cbr_specialist_vereist,
        )
    with col4:
        st.session_state.bevindingen_boven_niveau = st.checkbox(
            "Bevindingen komen boven niveau keurend arts uit",
            value=st.session_state.bevindingen_boven_niveau,
        )

    # ── Uitkomst ─────────────────────────────────────────────────────────────
    st.divider()
    st.subheader("Geadviseerd vervolgtraject")

    fysiek_nodig = any([
        st.session_state.twijfel_visus,
        st.session_state.twijfel_neuro,
        st.session_state.twijfel_mobiliteit,
        st.session_state.twijfel_syncope,
        st.session_state.twijfel_cognitie,
        st.session_state.twijfel_cardio,
        st.session_state.twijfel_diabetes,
    ])
    specialist_nodig = (
        st.session_state.cbr_specialist_vereist
        or st.session_state.bevindingen_boven_niveau
    )

    if specialist_nodig:
        st.error(
            "**Direct specialistisch traject vereist**\n\n"
            "De CBR-brief vraagt een specialist, of de bevindingen reiken buiten "
            "het domein van de keurend arts. Verwijs door en geef dit aan in ZorgDomein."
        )
        advies_kort = "Specialistisch traject"
    elif fysiek_nodig:
        twijfelgebieden = []
        if st.session_state.twijfel_visus:
            twijfelgebieden.append("visus")
        if st.session_state.twijfel_neuro:
            twijfelgebieden.append("neurologische uitval")
        if st.session_state.twijfel_mobiliteit:
            twijfelgebieden.append("mobiliteit")
        if st.session_state.twijfel_syncope:
            twijfelgebieden.append("syncope/collaps")
        if st.session_state.twijfel_cognitie:
            twijfelgebieden.append("cognitie/psyche")
        if st.session_state.twijfel_cardio:
            twijfelgebieden.append("cardiovasculaire belastbaarheid")
        if st.session_state.twijfel_diabetes:
            twijfelgebieden.append("diabetescontrole")

        st.warning(
            f"**Video-intake + fysiek consult nodig**\n\n"
            f"Twijfelgebieden: {', '.join(twijfelgebieden)}.\n\n"
            "Plan een kort fysiek consult voor objectivering van bovenstaande punten. "
            "Daarna artsreview en indienen via ZorgDomein."
        )
        advies_kort = f"Fysiek consult – {', '.join(twijfelgebieden)}"
    else:
        st.success(
            "**Alleen video-intake + artsreview voldoende**\n\n"
            "De CBR-vraag kan feitelijk worden beantwoord op basis van dossierinformatie "
            "en het videogesprek. Geen fysiek consult nodig.\n\n"
            "Vervolg: artsreview → indienen via ZorgDomein met ZD-code."
        )
        advies_kort = "Video + artsreview"

    # sla advies op voor gebruik in tab C
    st.session_state["_advies_kort"] = advies_kort

    st.divider()
    st.subheader("Indienroute")
    st.markdown(
        """
**Huidige hoofdroute – digitaal via ZorgDomein**
Gebruik de ZD-code uit de CBR-verwijsbrief om het juiste dossier te openen
en het formulier in te vullen.

**Oudere papieren route (historisch)**
Ondertekende formulieren werden aan de aanvrager meegegeven en door
hem/haar naar het CBR gestuurd. De actuele CBR-artsenpagina's sturen nu
op digitale indiening via ZorgDomein.
        """
    )

# ═════════════════════════════════════════════════════════════════════════════
# TAB C — CONCEPT-OUTPUT / SAMENVATTING
# ═════════════════════════════════════════════════════════════════════════════
with tab_c:
    st.header("C. Concept-output voor transcriptie")
    st.caption(
        "Onderstaande samenvatting is bedoeld voor uw interne triage en EPD-notitie. "
        "Dit is **geen** CBR-eindoordeel."
    )

    # ── Genereer samenvatting ────────────────────────────────────────────────
    def ja_nee(val: bool) -> str:
        return "Ja" if val else "Nee"

    advies_kort = st.session_state.get("_advies_kort", "— vul beslisboom in —")

    # Identiteit verificatie: naam + geboortedatum + zaaknummer aanwezig?
    identiteit_ok = bool(
        st.session_state.naam
        and st.session_state.zaaknummer
    )
    zd_ok = bool(st.session_state.zd_code and st.session_state.zd_code_gezien)

    samenvatting = f"""**Samenvatting groep 1 / niet-specialistisch**
*Gegenereerd op {datetime.now().strftime('%d-%m-%Y %H:%M')}*

---

**Identiteit geverifieerd:** {ja_nee(identiteit_ok)}
**ZD-code aanwezig:** {ja_nee(zd_ok)}

**CBR-verwijsvraag:** {st.session_state.reden_verwijzing or '—'}

**Relevante voorgeschiedenis:**
- Aandoening: {st.session_state.aandoening or '—'}
- Bekend sinds: {st.session_state.sinds_wanneer or '—'}
- Specialist betrokken: {st.session_state.specialist}
- Laatste exacerbatie/opname: {st.session_state.laatste_exacerbatie or '—'}

**Actuele behandeling:** {st.session_state.behandeling or '—'}

**Rijrelevante symptomen:**
- Actuele klachten: {st.session_state.actuele_klachten or '—'}
- Flauwvallen/insulten/hypo's/duizeligheid/visusproblemen/vermoeidheid: {st.session_state.flauwvallen_etc}{(' – ' + st.session_state.flauwvallen_toelichting) if st.session_state.flauwvallen_etc == 'Ja' and st.session_state.flauwvallen_toelichting else ''}
- Alcohol/drugs: {st.session_state.alcohol_drugs}{(' – ' + st.session_state.alcohol_drugs_toelichting) if st.session_state.alcohol_drugs != 'Niet relevant' and st.session_state.alcohol_drugs_toelichting else ''}
- Ongevallen/near misses: {st.session_state.ongelukken}{(' – ' + st.session_state.ongelukken_toelichting) if st.session_state.ongelukken == 'Ja' and st.session_state.ongelukken_toelichting else ''}

**Medicatie:** {st.session_state.medicatie or '—'}
**Bijwerkingen:** {st.session_state.bijwerkingen or '—'}

**Functionele beperkingen:** {st.session_state.functionele_impact or '—'}

**Werk en rijbelasting:** {st.session_state.werk_rijbelasting or '—'}

**Observaties tijdens video:**
- Contact: {st.session_state.contact}
- Inzicht: {st.session_state.inzicht}
- Snelheid van reageren: {st.session_state.reactiesnelheid}
- Grove motoriek: {st.session_state.grove_motoriek}
- Spraak/taal: {st.session_state.spraak_taal}
- Belastbaarheid: {st.session_state.belastbaarheid}
{('- Opmerkingen: ' + st.session_state.observatie_opmerkingen) if st.session_state.observatie_opmerkingen else ''}

**Ontvangen documentatie:**
- Verwijsbrief gezien: {ja_nee(st.session_state.verwijsbrief_gezien)}
- ZD-code gezien: {ja_nee(st.session_state.zd_code_gezien)}
- Specialistische brieven aanwezig: {ja_nee(st.session_state.spec_brieven)}
- Medicatieoverzicht aanwezig: {ja_nee(st.session_state.medicatieoverzicht)}
{('- Opmerkingen: ' + st.session_state.doc_opmerkingen) if st.session_state.doc_opmerkingen else ''}

---

**Advies voor eigen workflow (interne triage):** {advies_kort}

> *Let op: dit advies is voor interne triage, niet als CBR-eindoordeel.*
"""

    st.markdown(samenvatting)

    st.divider()

    # ── Download als platte tekst ────────────────────────────────────────────
    plain = samenvatting.replace("**", "").replace("*", "").replace("> ", "")
    st.download_button(
        label="Download samenvatting als .txt",
        data=plain,
        file_name=f"CBR_samenvatting_{st.session_state.naam.replace(' ', '_') or 'onbekend'}_{date.today().isoformat()}.txt",
        mime="text/plain",
    )

    st.info(
        "Kopieer of download de samenvatting en plak deze in uw EPD of secure note. "
        "Vervolgens handmatig invoeren in ZorgDomein met de ZD-code uit de verwijsbrief."
    )
