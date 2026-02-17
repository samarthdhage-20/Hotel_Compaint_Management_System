import re
import pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import warnings
import os
warnings.filterwarnings("ignore", category=UserWarning)

# ---------------- LOAD ARTIFACTS ----------------

model = SentenceTransformer("all-MiniLM-L6-v2")


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARTIFACTS_DIR = os.path.join(BASE_DIR, "artifacts")

df_path = os.path.join(ARTIFACTS_DIR, "df.pkl")
embeddings_path = os.path.join(ARTIFACTS_DIR, "embeddings.pkl")
kmeans_path = os.path.join(ARTIFACTS_DIR, "kmeans.pkl")

with open(df_path, "rb") as f:
    df = pickle.load(f)

with open(embeddings_path, "rb") as f:
    embeddings = pickle.load(f)

with open(kmeans_path, "rb") as f:
    kmeans = pickle.load(f)


# ---------------- CONFIG ----------------

cluster_names = {
    0: "Noise & Room Environment Issues",
    1: "Staff Behavior Issues",
    2: "Water, Bathroom & Cleanliness Issues",
    3: "Food & Beverage Issues",
    4: "Service & Process Delays",
    5: "Electrical / AC Failures",
    6: "TV & Electronics Issues",
    7: "Cooling & Temperature Issues"
}

NEGATIONS = [
    "not", "no", "never", "hardly", "barely",
    "wasn't", "isn't", "aren't", "weren't", "didn't","unclean","average"
]

POSITIVE_WORDS =  [
    "good","tasty","polite","nice","excellent","clean","friendly",
    "amazing","comfortable","spacious","luxurious","helpful","welcoming","courteous",
    "professional","attentive","efficient","prompt","fast","smooth","organized",
    "fresh","delicious","flavorful","savory","sweet","aromatic","well-cooked",
    "neat","tidy","spotless","hygienic","sanitized","bright","airy",
    "peaceful","quiet","relaxing","cozy","warm","inviting","charming",
    "beautiful","scenic","picturesque","modern","stylish","elegant","decorative",
    "affordable","reasonable","value","worthwhile","budget-friendly","economical","fair",
    "secure","safe","protected","trustworthy","reliable","dependable","honest",
    "flexible","understanding","accommodating","considerate","thoughtful","kind","generous",
    "memorable","unforgettable","pleasant","delightful","joyful","happy","satisfying",
    "efficient check-in","quick service","great view","amazing staff","comfortable bed",
    "clean bathroom","excellent food","friendly receptionist","helpful concierge","good ambiance",
    "nice pool","well-maintained","fresh towels","polite staff","professional service",
    "luxury experience","spacious room","peaceful stay","beautiful decor","great hospitality"]
    

# ---------------- UTILITY FUNCTIONS ----------------

def split_complaint(text):
    text = text.lower()
    parts = re.split(r'[.,!?]\s*', text)

    final = []
    conj = r'\s+(and|but|however|although|though|yet|while)\s+'

    for p in parts:
        sub = re.split(conj, p)
        for s in sub:
            if s in ["and","but","however","although","though","yet","while"]:
                continue
            s = s.strip()
            if len(s) > 5:
                final.append(s)
    return final


def is_positive(sentence):
    s = sentence.lower()

    for neg in NEGATIONS:
        for pos in POSITIVE_WORDS:
            if f"{neg} {pos}" in s:
                return False

    return any(p in s for p in POSITIVE_WORDS)


def map_appreciation(sentence):
    s = sentence.lower()

    # Food & Beverage
    if any(k in s for k in [
        "food","meal","breakfast","lunch","dinner","restaurant","cafe","bar",
        "tasty","delicious","flavorful","savory","sweet","chef","cuisine","buffet","dish","beverage","drink"
    ]):
        dept = "Food & Beverage"

    # Front Office / Reception
    elif any(k in s for k in [
        "reception","receptionist","front desk","manager","polite","rude","helpful","courteous",
        "welcoming","service","hospitality","check-in","check-out","booking","reservation","attentive"
    ]):
        dept = "Front Office"

    # Housekeeping
    elif any(k in s for k in [
        "clean","neat","tidy","hygiene","spotless","bathroom","toilet","room","bed","linen","towel",
        "fresh","organized","sanitized","trash","smell","fragrance","dust","housekeeping","maid"
    ]):
        dept = "Housekeeping"

    # Engineering & Maintenance
    elif any(k in s for k in [
        "ac","air conditioning","fan","light","lamp","bulb","power","electric","maintenance","engineer",
        "plumbing","water","shower","sink","heater","geyser","lift","elevator","generator","repair"
    ]):
        dept = "Engineering & Maintenance"

    # IT Support
    elif any(k in s for k in [
        "tv","wifi","internet","network","remote","system","computer","login","app","website",
        "signal","connection","router","online","streaming","device","technology"
    ]):
        dept = "IT Support"

    # Security
    elif any(k in s for k in [
        "security","guard","safe","safety","protection","secure","cctv","camera","surveillance",
        "trust","peace","watchman","patrol","emergency","alarm"
    ]):
        dept = "Security"

    # Accounts / Billing
    elif any(k in s for k in [
        "billing","payment","invoice","refund","account","transaction","receipt","charge","credit",
        "debit","cash","card","price","cost","fee","finance"
    ]):
        dept = "Accounts"

    else:
        # Default for appreciation not tied to a clear department
        dept = "Operations"

    return {
        "text": sentence,
        "department": dept,
        "type": "Appreciation"
    }


def classify_sentence(sentence):
    emb = model.encode([sentence])
    cluster_id = int(kmeans.predict(emb)[0])

    sims = cosine_similarity(emb, embeddings)[0]
    confidence = float(max(sims))

    return {
        "issue_text": sentence,
        "issue_type": cluster_names.get(cluster_id, "General Issue"),
        "department": map_appreciation(sentence)["department"],
        "priority": "High" if confidence > 0.75 else "Medium",
        "confidence": round(confidence, 2),
        "actions": "Refer SOP"
    }


# ---------------- MAIN ENTRY ----------------

def analyze_review(text):
    sentences = split_complaint(text)

    issues = []
    appreciations = []

    for s in sentences:
        if is_positive(s):
            appreciations.append(map_appreciation(s))
        else:
            issues.append(classify_sentence(s))


    return {
    "issues": issues,
    "appreciations": appreciations
}
