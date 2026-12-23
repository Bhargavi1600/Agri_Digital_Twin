"""Voice commands (English / Telugu). Page modules are not edited:
st.number_input, st.slider and st.selectbox are wrapped so spoken values pre-fill them."""
import functools
import hashlib
import io
import re

import speech_recognition as sr
import streamlit as st
from streamlit.delta_generator import DeltaGenerator

TEXT = {
    "en": {"mic": "🎙️ Speak a command", "type": "...or type it", "run": "Run command",
           "heard": "Heard", "nohear": "Could not understand. Please try again.",
           "offline": "Speech service unreachable. Type the command instead.",
           "nomatch": "No page or value found in that command.",
           "open": "Opened", "set": "Values", "clear": "Clear voice values",
           "help": 'Try: "open simulation" or "rainfall 1200 temperature 25 pesticides 100"'},
    "te": {"mic": "🎙️ ఆదేశం చెప్పండి", "type": "...లేదా టైప్ చేయండి", "run": "అమలు చేయి",
           "heard": "విన్నది", "nohear": "అర్థం కాలేదు. మళ్ళీ చెప్పండి.",
           "offline": "స్పీచ్ సర్వీస్ అందుబాటులో లేదు. టైప్ చేయండి.",
           "nomatch": "పేజీ లేదా విలువ కనబడలేదు.",
           "open": "తెరిచిన పేజీ", "set": "విలువలు", "clear": "వాయిస్ విలువలు తొలగించు",
           "help": 'ఉదా: "సిమ్యులేషన్" లేదా "వర్షపాతం 1200 ఉష్ణోగ్రత 25 పురుగుమందులు 100"'},
}

MENU_TE = {
    "Dashboard": "డాష్‌బోర్డ్", "Yield Prediction": "దిగుబడి అంచనా",
    "Demand Prediction": "డిమాండ్ అంచనా", "Sustainability": "సుస్థిరత",
    "Simulation": "సిమ్యులేషన్", "Explainability": "వివరణ",
}

PAGES = {
    "Dashboard": ["dashboard", "home page", "డాష్బోర్డ్", "డాష్ బోర్డ్"],
    "Demand Prediction": ["demand", "డిమాండ్", "గిరాకీ"],
    "Sustainability": ["sustainab", "సుస్థిర", "స్థిరత్వ", "సస్టైనబిలిటీ"],
    "Simulation": ["simulat", "సిమ్యులేషన్", "సిమ్యులేట్", "అనుకరణ"],
    "Explainability": ["explain", "వివరణ", "వివరించు", "ఎక్స్ప్లెయిన్"],
    "Yield Prediction": ["yield", "దిగుబడి", "ఈల్డ్"],
}

# spoken word -> field. Also used to recognise widget labels on your pages.
FIELDS = {
    "rainfall": ["rain", "వర్షపాతం", "వర్షం", "వాన"],
    "temperature": ["temp", "ఉష్ణోగ్రత", "టెంపరేచర్"],
    "pesticides": ["pesticide", "పురుగుమందు", "పురుగు మందు", "పెస్టిసైడ్"],
    "yield": ["yield", "దిగుబడి", "ఈల్డ్"],
}

CROPS = {  # Telugu -> English names used in the dataset
    "వరి": "rice", "బియ్యం": "rice", "గోధుమ": "wheat", "మొక్కజొన్న": "maize",
    "బంగాళదుంప": "potato", "బంగాళాదుంప": "potato", "జొన్న": "sorghum",
    "సోయా": "soybean", "కర్ర పెండలం": "cassava", "కర్రపెండలం": "cassava",
    "చిలగడదుంప": "sweet potato",
}

DIGITS = str.maketrans("౦౧౨౩౪౫౬౭౮౯", "0123456789")


def _normalise(text):
    text = text.lower().translate(DIGITS).replace("\u200c", "")
    return re.sub(r"(?<=\d),(?=\d)", "", text)


def _pattern(word):
    """English words must start a word ("rain" must not match "training")."""
    return (r"\b" if word.isascii() else "") + re.escape(word)


def parse_command(text):
    """Return (page or None, {field: number})."""
    text = _normalise(text)
    hits = sorted(
        (m.start(), m.end(), field)
        for field, words in FIELDS.items()
        for w in words
        for m in re.finditer(_pattern(w) + r"[^\s\d]*", text)
    )
    numbers = [(m.start(), float(m.group())) for m in re.finditer(r"-?\d+(?:\.\d+)?", text)]
    # "1200 rainfall" (number first) versus "rainfall 1200"
    number_first = bool(hits and numbers) and numbers[0][0] < hits[0][0] and numbers[-1][0] < hits[-1][0]

    values = {}
    for i, (start, end, field) in enumerate(hits):
        if number_first:
            left = hits[i - 1][1] if i else 0
            found = [n for p, n in numbers if left <= p < start][-1:]
        else:
            right = hits[i + 1][0] if i + 1 < len(hits) else len(text)
            found = [n for p, n in numbers if end <= p < right][:1]
        if found:
            values[field] = found[0]

    page = None
    for name, words in PAGES.items():
        if name == "Yield Prediction" and "yield" in values:
            continue
        if any(w in text for w in words):
            page = name
            break
    return page, values


def transcribe(wav_bytes, lang):
    recogniser = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(wav_bytes)) as source:
        audio = recogniser.record(source)
    return recogniser.recognize_google(audio, language="te-IN" if lang == "te" else "en-IN")


def _apply(command, lang):
    t = TEXT[lang]
    page, values = parse_command(command)
    spoken = _normalise(command)
    for telugu, english in CROPS.items():
        if telugu in spoken:
            spoken += " " + english

    ss = st.session_state
    ss.voice_version = ss.get("voice_version", 0) + 1
    ss.voice_text = spoken
    ss.voice_values = {**ss.get("voice_values", {}), **values}
    # only the fields named in this command get overwritten
    ss.voice_field_version = {**ss.get("voice_field_version", {}),
                              **{field: ss.voice_version for field in values}}
    if page:
        ss.menu = page  # runs before the radio is drawn, so this is allowed

    parts = [f'{t["heard"]}: {command}']
    if page:
        parts.append(f'{t["open"]}: {MENU_TE[page] if lang == "te" else page}')
    if values:
        parts.append(f'{t["set"]}: ' + ", ".join(f"{k} = {v:g}" for k, v in values.items()))
    if not page and not values:
        parts.append(t["nomatch"])
    ss.voice_message = "  \n".join(parts)


def voice_panel(lang):
    """Draw the sidebar controls. Call BEFORE the navigation radio."""
    t, ss = TEXT[lang], st.session_state
    side = st.sidebar

    audio = side.audio_input(t["mic"], key="voice_audio")
    if audio is not None:
        data = audio.getvalue()
        digest = hashlib.md5(data + lang.encode()).hexdigest()
        if ss.get("voice_digest") != digest:  # handle each recording only once
            ss.voice_digest = digest
            try:
                with st.spinner("..."):
                    _apply(transcribe(data, lang), lang)
            except sr.UnknownValueError:
                ss.voice_message = t["nohear"]
            except (sr.RequestError, OSError, ValueError):
                ss.voice_message = t["offline"]

    with side.form("voice_typed", clear_on_submit=True):
        typed = st.text_input(t["type"])
        if st.form_submit_button(t["run"]) and typed.strip():
            _apply(typed, lang)

    side.caption(t["help"])
    if ss.get("voice_message"):
        side.info(ss.voice_message)
    if ss.get("voice_values") or ss.get("voice_text"):
        if side.button(t["clear"]):
            for k in ("voice_values", "voice_text", "voice_message", "voice_choices"):
                ss.pop(k, None)
            st.rerun()


# ---------------- widget wrappers ----------------
def _field_of(label):
    label = str(label).lower()
    # "yield" last, so a label such as "Rainfall affecting yield" is read as rainfall
    for field, words in FIELDS.items():
        if any(re.search(_pattern(w), label) for w in words):
            return field
    return None


def _set_widget(kwargs, key_base, value, version):
    """Give the widget a new value once per voice command that names it."""
    ss = st.session_state
    if kwargs.get("key") is None:  # our own key: override the default value
        kwargs["key"] = f"voice::{key_base}::{version}"
        return True
    marker = f"voice_done::{kwargs['key']}"  # page has its own key: keep it
    if ss.get(marker) != version or kwargs["key"] not in ss:  # also after leaving the page
        ss[marker] = version
        ss[kwargs["key"]] = value
    return False


def _wrap_number(original, names, is_method):
    @functools.wraps(original)
    def wrapper(*args, **kwargs):
        head = args[:1] if is_method else ()
        rest = args[1:] if is_method else args
        call = {**dict(zip(names, rest)), **kwargs}
        field = _field_of(call.get("label"))
        value = st.session_state.get("voice_values", {}).get(field)
        current = call.get("value")
        if value is None or isinstance(current, (tuple, list)):
            return original(*args, **kwargs)

        lo, hi = call.get("min_value"), call.get("max_value")
        kinds = [x for x in (lo, hi, current, call.get("step")) if isinstance(x, (int, float))]
        if lo is not None:
            value = max(value, lo)
        if hi is not None:
            value = min(value, hi)
        value = int(round(value)) if kinds and all(isinstance(x, int) for x in kinds) else float(value)

        label = call.get("label")
        if _set_widget(call, label, value, st.session_state.voice_field_version[field]):
            call["value"] = value
        else:
            call.pop("value", None)
        return original(*head, **call)
    return wrapper


def _wrap_select(original, is_method):
    @functools.wraps(original)
    def wrapper(*args, **kwargs):
        head = args[:1] if is_method else ()
        rest = args[1:] if is_method else args
        call = {**dict(zip(("label", "options", "index"), rest)), **kwargs}
        ss = st.session_state
        label, options = call.get("label"), list(call.get("options", []))
        spoken, version = ss.get("voice_text", ""), ss.get("voice_version", 0)
        matches = [o for o in options
                   if len(str(o)) > 2 and re.search(r"\b" + re.escape(str(o).lower().split(",")[0]), spoken)]
        choices = ss.setdefault("voice_choices", {})
        if matches:
            best = max(matches, key=lambda o: len(str(o)))
            if choices.get(label, (None, None))[1] != version:
                choices[label] = (best, version)
        if label not in choices or choices[label][0] not in options:
            return original(*args, **kwargs)
        option, chosen_at = choices[label]
        call["options"] = options
        if _set_widget(call, label, option, chosen_at):
            call["index"] = options.index(option)
        else:
            call.pop("index", None)
        return original(*head, **call)
    return wrapper


def install_voice_hooks():
    if getattr(st, "_voice_hooks", False):
        return
    specs = {
        "number_input": ("label", "min_value", "max_value", "value", "step", "format", "key"),
        "slider": ("label", "min_value", "max_value", "value", "step", "format", "key"),
    }
    for name, names in specs.items():
        setattr(DeltaGenerator, name, _wrap_number(getattr(DeltaGenerator, name), names, True))
        # st.x was bound before the class was patched, so rebind it to the main container
        setattr(st, name, getattr(st._main, name))
    DeltaGenerator.selectbox = _wrap_select(DeltaGenerator.selectbox, True)
    st.selectbox = st._main.selectbox
    st._voice_hooks = True
