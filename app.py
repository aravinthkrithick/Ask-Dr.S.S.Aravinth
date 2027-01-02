try:
    from detailed_co1 import CO1_DETAILED
except:
    CO1_DETAILED={}
try:
    from detailed_co2 import CO2_DETAILED, EXTRA_EXAMPLES
except:
    CO2_DETAILED={}; EXTRA_EXAMPLES={}
try:
    from detailed_co3 import CO3_DETAILED, EXTRA_EXAMPLES3
except:
    CO3_DETAILED={}; EXTRA_EXAMPLES3={}
try:
    from detailed_co4 import CO4_DETAILED, EXTRA_EXAMPLES4
except:
    CO4_DETAILED={}; EXTRA_EXAMPLES4={}

import csv, math, re, os
from collections import Counter, defaultdict
import streamlit as st
from escalation import save_escalation
try:
    from quiz_data import QUIZ_DATA
except:
    QUIZ_DATA={}
try:
    from self_assessment import SELF_QUESTIONS
except:
    SELF_QUESTIONS={}
try:
    from skilling_data import EXPERIMENTS
except:
    EXPERIMENTS=[]
try:
    from diagrams import SCHEMATICS, draw_schematic
except Exception as e:
    SCHEMATICS={}; print(e)
st.set_page_config(page_title="Ask Dr. S. S. Aravinth", layout="wide")
st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #eef4ff 0%, #ffffff 55%, #fff7e6 100%);}
section[data-testid="stSidebar"] {background: linear-gradient(180deg, #0b2a5b, #123f7b);}
section[data-testid="stSidebar"] * {color: white !important;}
section[data-testid="stSidebar"] div[data-baseweb="select"] * {color: #0b2a5b !important;}
section[data-testid="stSidebar"] input {color: #0b2a5b !important;}
h1 {color: #0b2a5b !important; font-size: 42px !important;}
h2, h3 {color: #123f7b !important;}
.stButton > button {background: #0b2a5b; color: white; border-radius: 12px; border: none; padding: 10px 22px; font-weight: bold;}
.stButton > button:hover {background: #f2b705; color: #0b2a5b;}
div[data-testid="stMetric"] {background: white; border-radius: 16px; padding: 16px; box-shadow: 0 4px 18px rgba(0,0,0,0.12);}
input {border-radius: 12px !important;}
</style>
""", unsafe_allow_html=True)
def load(path):
    if not os.path.exists(path): return []
    with open(path,encoding="utf-8") as f: return list(csv.DictReader(f))
NOTES=load("data/notes.csv"); QUIZ=load("data/quiz.csv"); SYLLABUS=load("data/syllabus.csv"); INTENTS=load("data/intents.csv")
STOP=set("what is the a an in of to me give explain puriyala pannu please".split())
def tokens(s): return [w for w in re.findall(r"[a-z0-9]+",s.lower()) if w not in STOP]
def router(query):
    q=set(tokens(query)); scores=Counter(); totals=Counter()
    for r in INTENTS:
        words=set(tokens(r["text"])); totals[r["intent"]]+=1
        scores[r["intent"]]+=len(q & words)
    if not scores or max(scores.values())==0: return "unknown",0.0
    intent=scores.most_common(1)[0][0]; return intent, min(1.0, scores[intent]/max(1,len(q)))
def search_note(query):
    q=query.lower(); qt=set(tokens(query)); best=None; best_score=0
    for n in NOTES:
        score=0
        if n["topic"].lower() in q: score+=10
        for phrase in n["keywords"].split():
            if phrase in qt: score+=2
        score+=len(qt & set(tokens(n["topic"]+" "+n["keywords"]+" "+n["definition"])))
        if "chatbot" in qt and n["topic_no"]=="3" and "architecture" not in qt and "types" not in qt: score+=8
        if score>best_score: best_score=score; best=n
    return best,best_score
def detailed_answer(query):
    q = query.lower(); qt = set(tokens(query)); best = None; best_score = 0
    for tn, d in {**CO1_DETAILED, **CO2_DETAILED, **CO3_DETAILED, **CO4_DETAILED}.items():
        text = d["title"] + " " + d["definition"] + " " + " ".join(d["key_points"])
        score = len(qt & set(tokens(text)))
        if d["title"].lower() in q: score += 10
        if score > best_score: best_score = score; best = (tn, d)
    if not best or best_score < 2: return None
    tn, d = best
    if "example" in q: ans = "Definition:\n" + d["definition"] + "\n\nExample:\n" + d["example"] + "\n\nKey Points:\n" + "\n".join(["- " + k for k in d["key_points"]])
    elif "activity" in q: ans = d["activity"]
    elif "viva" in q: ans = d["viva"]
    elif "summary" in q: ans = d["summary"]
    elif "key point" in q or "points" in q: ans = "\n".join(["- " + k for k in d["key_points"]])
    else: ans = "Definition:\n" + d["definition"] + "\n\nDetailed Explanation:\n" + d["detailed"] + "\n\nKey Points:\n" + "\n".join(["- " + k for k in d["key_points"]]) + "\n\nFlow:\n" + d["flow"] + "\n\nExample:\n" + d["example"] + "\n\nMore Examples:\n" + {**EXTRA_EXAMPLES, **EXTRA_EXAMPLES3, **EXTRA_EXAMPLES4}.get(tn, "") + "\n\nSummary:\n" + d["summary"]
    return f"Topic {tn} CO{1 if tn<=10 else 2 if tn<=20 else 3 if tn<=30 else 4}: {d['title']}\n\n{ans}", best_score
def orchestrator(query):
    trace=[]; intent,conf=router(query); trace.append(f"Router Agent: intent={intent}, confidence={conf:.2f}")
    q=query.lower()
    if intent=="greeting": return "Hello. Ask me any doubt from CO1 to CO4.",trace
    if intent=="quiz":
        rows=QUIZ[:5]; ans="\n\n".join([f"Q{i+1}. {r['question']}\nA. {r['option_a']}\nB. {r['option_b']}\nC. {r['option_c']}\nD. {r['option_d']}" for i,r in enumerate(rows)])
        trace.append("Quiz Agent: gave 5 MCQ questions"); return ans,trace
    if intent=="syllabus":
        m=re.search(r"unit\s*([1-4])|co\s*([1-4])",q); co=(m.group(1) or m.group(2)) if m else "1"
        rows=[r for r in SYLLABUS if r["co"]==co]; trace.append(f"Syllabus Agent: CO{co} topics")
        return f"CO{co} Topics:\n"+"\n".join([f"{r['topic_no']}. {r['topic']}" for r in rows]),trace
    if intent=="plan":
        m=re.search(r"(\d+)\s*day",q); days=int(m.group(1)) if m else 3
        trace.append("Planner Agent: revision plan created")
        return "\n".join([f"Day {d+1}: CO{d%4+1} topics revision and quiz practice" for d in range(days)]),trace
    da = detailed_answer(query)
    if da:
        trace.append(f"Knowledge Agent: detailed CO1 matched, score={da[1]}")
        trace.append("Critic Agent: passed")
        return da[0], trace
    note,score=search_note(query); trace.append(f"Knowledge Agent: matched {note['topic'] if note else 'none'}, score={score}")
    if conf<0.25 or score<3:
        ticket=save_escalation(query,"low confidence or no confirmed source")
        trace.append("Critic Agent: no confirmed source, escalated to faculty")
        trace.append("Escalation Agent: ticket "+ticket+" saved")
        return "I do not have confirmed answer from subject notes. Escalated to faculty. Ticket: "+ticket,trace
    trace.append("Critic Agent: passed")
    if "example" in q: ans = note["example"]
    elif "activity" in q: ans = note["activity"]
    elif "viva" in q: ans = note["viva"]
    else: ans = note["definition"] + "\n\nExample: " + note["example"] + "\n\nActivity: " + note["activity"]
    return f"Topic {note['topic_no']} CO{note['co']}: {note['topic']}\n\n{ans}",trace
st.markdown("""<style>
section[data-testid="stSidebar"] {display:none;}
.st-key-navpanel {position:fixed; right:0; top:0; width:280px; height:100vh; background:linear-gradient(180deg,#0b2a5b,#123f7b); padding:90px 22px; z-index:999;}
.st-key-navpanel label {color:white !important; font-weight:bold;}
.block-container {padding-right:310px !important;}
</style>""", unsafe_allow_html=True)
with st.container(key="navpanel"):
    page=st.selectbox("Select Page",["Ask Doubt","Learn CO1 to CO4","Quiz","Self Assessment","Skilling Exercise"])
st.markdown('''
<style>
div[data-testid="stMetricValue"], div[data-testid="stMetricLabel"], div[data-testid="stMetricLabel"] p {color:#0b2a5b !important;}
</style>
''', unsafe_allow_html=True)
st.markdown('''
<style>
h1, h2, h3, h4, h5, h6, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {color:#0b2a5b !important;}
.stMarkdown p, .stMarkdown li, label, .stSelectbox label {color:#0b2a5b !important;}
</style>
''', unsafe_allow_html=True)
left, right = st.columns([1,3])
with left:
    if os.path.exists('kl_logo.png'): st.image('kl_logo.png', width=220)
with right:
    st.title('Ask Dr. S. S. Aravinth')
    st.markdown('<p style="font-size:20px; font-weight:900; color:#0b2a5b;">Course Code: 24ALT3303</p>', unsafe_allow_html=True)
    st.markdown('<p style="font-size:20px; font-weight:900; color:#0b2a5b;">Course Name: Conversational AI and Chatbot Development</p>', unsafe_allow_html=True)
    st.markdown('<p style="font-size:18px; font-weight:900; color:#123f7b;">Even Semester - 2026-2027</p>', unsafe_allow_html=True)
st.markdown('''<div style="font-family:Georgia; font-size:16px; font-style:italic; color:#222222; line-height:1.5; background:#ffffff; padding:16px; border-radius:14px; text-align:justify;">
This is an Agentic Academic Mentor Chatbot that helps students learn the full Conversational AI subject through detailed topic learning, doubt answering, examples, quiz and faculty escalation. It covers CO1 to CO4 with 40 topics, viva questions, classroom activities and summary for easy revision.
</div>''', unsafe_allow_html=True)
m1,m2,m3,m4 = st.columns(4)
for col, label, value in [(m1,'Course Outcomes','4'),(m2,'Total Topics','40'),(m3,'Agents','6'),(m4,'Quiz Questions','40')]:
    col.markdown(f'<div style="background:white;border-radius:16px;padding:16px;box-shadow:0 4px 18px rgba(0,0,0,0.12);text-align:center;"><div style="color:#555555;font-size:14px;">{label}</div><div style="color:#0b2a5b;font-size:32px;font-weight:bold;">{value}</div></div>', unsafe_allow_html=True)
c1,c2,c3,c4 = st.columns(4)
c1.success('CO1\n\nFoundations of Conversational AI\n\nTopics 1-10')
c2.info('CO2\n\nNLP and Dialogue\n\nTopics 11-20')
c3.warning('CO3\n\nML for Chatbots\n\nTopics 21-30')
c4.error('CO4\n\nDeployment and Ethics\n\nTopics 31-40')
st.divider()
if page=="Ask Doubt":
    st.subheader('Ask Your Doubt')
    st.write('Click suggested question or type your own doubt below.')
    clicked = None
    suggested = ["What is chatbot?","What is Conversational AI?","What is tokenization?","Give example for NER","What is intent classification?","What is TF-IDF?","What is chatbot deployment?","Give example for rule-based chatbot"]
    cols = st.columns(4)
    for i, q in enumerate(suggested):
        if cols[i % 4].button(q): clicked = q.lower()
    q=st.chat_input("Ask doubt from CO1 to CO4") or clicked
    if q:
        st.chat_message("user").write(q); ans,trace=orchestrator(q); st.chat_message("assistant").write(ans)
        with st.expander("Agent Trace Log"): st.write("\n".join(trace))
elif page=="Learn CO1 to CO4":
    co=st.selectbox("Select CO",["1","2","3","4"]); rows=[n for n in NOTES if n["co"]==co]
    topic=st.selectbox("Select Topic",[r["topic_no"]+". "+r["topic"] for r in rows]); n=rows[[r["topic_no"]+". "+r["topic"] for r in rows].index(topic)]
    tn=int(n["topic_no"]); d=CO1_DETAILED.get(tn) if co=="1" else CO2_DETAILED.get(tn) if co=="2" else CO3_DETAILED.get(tn) if co=="3" else CO4_DETAILED.get(tn) if co=="4" else None
    if d:
        st.subheader(str(tn)+". "+d["title"])
        st.info("Definition: "+d["definition"])
        st.markdown("**Detailed Explanation:** "+d["detailed"])
        st.markdown("**Key Points:**")
        for k in d["key_points"]: st.write("- "+k)
        st.markdown("**Flow:**"); st.code(d["flow"])
        if tn in SCHEMATICS:
            st.markdown("#### Schematic Diagram")
            st.pyplot(draw_schematic(tn))
        if tn==7 and os.path.exists("architecture.png"): st.image("architecture.png", caption="Architecture of Conversational AI System", width=700)
        st.success("Example: "+d["example"])
        all_ex = {**EXTRA_EXAMPLES, **EXTRA_EXAMPLES3}
        if tn in all_ex:
            st.success("More Examples:")
            for line in all_ex[tn].splitlines(): st.write(line)
        st.info("Classroom Activity: "+d["activity"])
        st.warning("Viva: "+d["viva"])
        st.success("Summary: "+d["summary"])
    else:
        st.subheader(n["topic"]); st.info("Definition: "+n["definition"]); st.success("Example: "+n["example"]); st.info("Activity: "+n["activity"]); st.warning("Viva: "+n["viva"])
elif page=="NLP Lab":
    s=st.text_input("Enter sentence","Book the AI lab tomorrow morning")
    if st.button("Run NLP Pipeline"):
        clean=re.sub(r"[^a-z0-9 ]","",s.lower()); toks=clean.split(); stop=set("the a an is to".split()); kept=[t for t in toks if t not in stop]
        st.write("Normalized:",clean); st.write("Tokens:",toks); st.write("After stop words removal:",kept)
        st.write("Stemming sample:",[t[:-3] if t.endswith("ing") else t for t in kept])
        st.write("Intent guess: book_lab" if "book" in toks else "Intent guess: doubt")
        st.write("Entity guess:",[t for t in toks if t in ["tomorrow","today","morning","evening"]])
elif page=="ML Lab":
    if st.button("Train and Evaluate Intent Classifier"):
        train=INTENTS[::2]; test=INTENTS[1::2]; correct=0
        for r in test:
            pred,_=router(r["text"])
            if pred==r["intent"]: correct+=1
        acc=correct/max(1,len(test)); st.write(f"Training examples: {len(train)}"); st.write(f"Testing examples: {len(test)}")
        st.write(f"Accuracy: {acc:.2f}"); st.write("Precision, Recall, F1: discussed using correct and wrong predictions in viva")
elif page=="Quiz":
    st.subheader("Quiz: 10 Questions per CO")
    co=st.selectbox("Select CO for Quiz",["1","2","3","4"])
    rows=QUIZ_DATA.get(co, [])
    answers=[]
    for i,(q,opts,ans) in enumerate(rows):
        st.write(f"Q{i+1}. {q}")
        answers.append(st.radio("Select answer", opts, key=f"quiz_{co}_{i}"))
    if st.button("Submit Quiz"):
        score=0
        for i,(q,opts,ans) in enumerate(rows):
            if answers[i]==ans:
                score+=1; st.success(f"Q{i+1} Correct")
            else:
                st.error(f"Q{i+1} Wrong. Correct answer: {ans}")
        st.subheader(f"Your Score: {score} / {len(rows)}")
        if score>=8: st.success("Excellent")
        elif score>=5: st.info("Good. Revise wrong questions.")
        else: st.warning("Revise CO topics and try again.")
elif page=="Self Assessment":
    st.subheader("Self Assessment: 10 Questions per CO")
    co=st.selectbox("Select CO for Self Assessment",["1","2","3","4"])
    for i,q in enumerate(SELF_QUESTIONS.get(co, [])):
        st.write(f"Q{i+1}. {q}")
        st.text_area("Write your answer", key=f"self_{co}_{i}", height=70)
    if st.button("Submit Self Assessment"):
        st.success("Self assessment submitted. Compare your answers with Learn page topics.")
elif page=="Skilling Exercise":
    st.subheader("Skilling Exercise")
    titles=[f"Experiment {i+1}: {e['title']}" for i,e in enumerate(EXPERIMENTS)]
    selected=st.selectbox("Select Experiment", titles)
    exp=EXPERIMENTS[titles.index(selected)]
    st.markdown(f"### {selected}")
    st.markdown("#### Explanation")
    st.info(exp["explanation"])
    st.markdown("#### Program")
    st.code(exp["program"], language="python")
    st.markdown("#### Output")
    st.code(exp["output"], language="text")
elif page=="Testing Panel":
    cases=[("what is chatbot","Chatbot"),("what is tokenization","Tokenization"),("what topics in unit 3","CO3"),("give me quiz","Q1"),("who won yesterday cricket match","Escalated")]
    if st.button("Run Test Cases"):
        for q,exp in cases:
            ans,trace=orchestrator(q); st.write(q,"=>","PASS" if exp.lower() in ans.lower() else "FAIL")
elif page=="Faculty Tickets":
    rows=load("data/escalations.csv")
    st.write(rows if rows else "No escalation tickets yet")



