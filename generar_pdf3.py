from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# ── Paleta "Ocean Depths" ──────────────────────────────
C_TITLE   = colors.HexColor('#0D47A1')   # azul oscuro
C_SEC     = colors.HexColor('#1565C0')   # azul medio
C_EX      = colors.HexColor('#1976D2')   # azul claro
C_OJO_BG  = colors.HexColor('#E3F2FD')   # fondo ojo azul muy claro
C_OJO_BD  = colors.HexColor('#42A5F5')   # borde ojo
C_REF_BG  = colors.HexColor('#E8F5E9')   # fondo ref verde claro
C_REF_BD  = colors.HexColor('#66BB6A')   # borde ref
C_HR      = colors.HexColor('#90CAF9')
C_DARK    = colors.HexColor('#1A1A2E')
C_MID     = colors.HexColor('#424242')
C_LIGHT   = colors.HexColor('#757575')
C_WHITE   = colors.white

styles = getSampleStyleSheet()

def ps(name, parent='Normal', **kw):
    return ParagraphStyle(name, parent=styles[parent], **kw)

title_s = ps('TT','Title', fontSize=20, textColor=C_TITLE, spaceAfter=2, alignment=TA_CENTER)
sub_s   = ps('SS','Normal', fontSize=10, textColor=C_MID, spaceAfter=10, alignment=TA_CENTER)
sec_s   = ps('SC','Normal', fontSize=13, textColor=C_SEC, spaceBefore=12, spaceAfter=5,
             fontName='Helvetica-Bold')
ex_s    = ps('EX','Normal', fontSize=11, textColor=C_EX, spaceBefore=8, spaceAfter=4,
             fontName='Helvetica-Bold')
body_s  = ps('BO','Normal', fontSize=10.5, leading=15, spaceAfter=4, textColor=C_DARK)
ojo_s   = ps('OJ','Normal', fontSize=9.5, leading=14, spaceAfter=7,
             backColor=C_OJO_BG, borderColor=C_OJO_BD, borderWidth=1.2, borderPadding=6,
             leftIndent=4, rightIndent=4, textColor=C_DARK)
ref_s   = ps('RF','Normal', fontSize=9.5, leading=14, spaceAfter=5,
             backColor=C_REF_BG, borderColor=C_REF_BD, borderWidth=1.2, borderPadding=6,
             leftIndent=4, rightIndent=4, textColor=C_DARK)
item_s  = ps('IT','Normal', fontSize=10.5, leading=20, spaceAfter=6, leftIndent=10,
             textColor=C_DARK)
small_s = ps('SM','Normal', fontSize=9, textColor=C_LIGHT)

def hr(): return HRFlowable(width="100%", color=C_HR, thickness=0.9)

def tbl_header(data, col_widths, hdr_color=C_SEC):
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0), hdr_color),
        ('TEXTCOLOR', (0,0),(-1,0), C_WHITE),
        ('FONTNAME',  (0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',  (0,0),(-1,-1), 8.5),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#F0F8FF'), C_WHITE]),
        ('GRID',(0,0),(-1,-1), 0.4, colors.HexColor('#CCCCCC')),
        ('TOPPADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),4),
        ('LEFTPADDING',(0,0),(-1,-1),5),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
    ]))
    return t

# ══════════════════════════════════════════════════════
doc = SimpleDocTemplate(
    "/Users/carlos/Documents/ANTONELLA 2O26/German B2.1/Prueba1/LEKTION 5 TO 10/Prueba1/Practica_B21_Teil3.pdf",
    pagesize=A4,
    topMargin=1.3*cm, bottomMargin=1.3*cm,
    leftMargin=1.7*cm, rightMargin=1.7*cm
)
story = []

# ── PORTADA ───────────────────────────────────────────
story.append(Paragraph("Deutsch B2.1 — Übungstest III", title_s))
story.append(Paragraph(
    "Fragewörter · Wortstellung · Konjunktiv II · Zweiteilige Konnektoren · "
    "Finalsätze · Konnektoren dazu/dafür · Kommunikation · "
    "Wortfamilien · Vorstellungsgespräch · Wortschatz Sport & Gesundheit",
    sub_s
))
story.append(hr())
story.append(Spacer(1,6))

# ══════════════ TEIL 1: FRAGEWÖRTER ══════════════════
story.append(Paragraph("Teil 1 — Fragewörter", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> Las Fragewörter (palabras interrogativas) preguntan por "
    "diferentes elementos de la oración. Las que empiezan con <b>Wo-</b> o <b>Wor-</b> "
    "preguntan por cosas/conceptos; las que llevan <b>Mit wem, Von wem...</b> "
    "preguntan por personas.",
    ref_s
))
story.append(tbl_header([
    ["Fragewort","Pregunta por","Ejemplo"],
    ["Warum","causa / razón","Warum bist du so müde?"],
    ["Womit","instrumento/cosa (con qué)","Womit fährst du zur Arbeit?"],
    ["Mit wem","persona (con quién)","Mit wem gehst du ins Kino?"],
    ["Wie","modo (cómo)","Wie hast du das gemacht?"],
    ["Wann","momento puntual","Wann beginnt der Kurs?"],
    ["Wie lange","duración","Wie lange lernst du schon Deutsch?"],
    ["Wohin","destino (adónde)","Wohin fährst du im Urlaub?"],
    ["Seit wann","inicio hasta ahora","Seit wann wohnst du hier?"],
    ["Wofür","finalidad/cosa (para qué)","Wofür brauchst du das Geld?"],
    ["Wie oft","frecuencia","Wie oft gehst du ins Fitnessstudio?"],
    ["Wo","lugar (dónde)","Wo wohnst du?"],
], [3.5*cm, 4.5*cm, 9.8*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 1A: Welches Fragewort passt?", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> Si la respuesta menciona una PERSONA usa <i>Mit wem / Von wem / Für wen</i>. "
    "Si menciona una COSA usa <i>Womit / Wofür / Worüber</i>. "
    "Si es duración → <i>Wie lange</i>. Si es desde cuándo → <i>Seit wann</i>.",
    ojo_s
))
story.append(Paragraph("Escribe la Fragewort correcta para cada respuesta:", body_s))

ub1a = [
    "a) _____________ lernst du Deutsch? — Seit drei Jahren.",
    "b) _____________ fährst du zur Uni? — Mit dem Fahrrad.",
    "c) _____________ gehst du einkaufen? — Mit meiner Schwester.",
    "d) _____________ bist du so spät? — Weil der Bus Verspätung hatte.",
    "e) _____________ wohnst du in Deutschland? — Seit 2020.",
    "f) _____________ gehst du ins Fitnessstudio? — Dreimal pro Woche.",
    "g) _____________ fährst du im Sommer? — Nach Spanien.",
    "h) _____________ brauchst du das? — Für meine Hausaufgaben.",
]
for l in ub1a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,6))
story.append(Paragraph("Übung 1B: Frage formulieren", ex_s))
story.append(Paragraph(
    "Escribe la pregunta completa para cada respuesta dada:",
    body_s
))
ub1b = [
    "a) _____________________________________________ ? — Ich wohne in München.",
    "b) _____________________________________________ ? — Ich lerne Deutsch, weil es mir Spaß macht.",
    "c) _____________________________________________ ? — Ich fahre mit dem Zug.",
    "d) _____________________________________________ ? — Ich lerne seit zwei Jahren.",
]
for l in ub1b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 2: WORTSTELLUNG ══════════════════
story.append(Paragraph("Teil 2 — Wortstellung im Mittelfeld", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> En el Mittelfeld (campo medio entre verbo conjugado y verbo final), "
    "el orden típico es: <b>Dativergänzung → Akkusativergänzung → Präpositionalergänzung</b>. "
    "Las <b>Ergänzungen</b> son obligatorias (el verbo las exige). "
    "Las <b>Angaben</b> son opcionales (añaden información extra: Te-Ka-Mo-Lo).",
    ref_s
))
story.append(tbl_header([
    ["Tipo","¿Qué es?","Ejemplo"],
    ["Dativergänzung","objeto indirecto obligatorio","geben + jemandem"],
    ["Akkusativergänzung","objeto directo obligatorio","geben + etwas"],
    ["Präpositionalerg.","complemento prep. obligatorio","warten + auf jemanden"],
    ["Angabe (Te)","info temporal opcional","gestern, morgen, oft..."],
    ["Angabe (Ka)","info causal opcional","wegen des Wetters, weil..."],
    ["Angabe (Mo)","info modal opcional","schnell, mit Freude..."],
    ["Angabe (Lo)","info local opcional","in Berlin, zu Hause..."],
], [3.5*cm, 5.5*cm, 8.8*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 2A: Ordne den Satz richtig!", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> orden en el Mittelfeld: Dat.Erg. → Akk.Erg. → Präp.Erg. → Angaben (Te-Ka-Mo-Lo). "
    "Si el Akkusativ es PRONOMBRE (es, ihn, sie...) va ANTES del Dativ.",
    ojo_s
))
ub2a = [
    "a) Er / hat / gestern / seiner Mutter / einen Brief / geschrieben.",
    "   → _______________________________________________",
    "b) Sie / gibt / ihrem Bruder / es / sofort.",
    "   → _______________________________________________",
    "c) Wir / warten / seit einer Stunde / auf den Bus / ungeduldig / hier.",
    "   → _______________________________________________",
    "d) Ich / habe / meinem Chef / den Bericht / geschickt / gestern / per E-Mail.",
    "   → _______________________________________________",
]
for l in ub2a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,4))
story.append(Paragraph("Übung 2B: Ergänzung oder Angabe?", ex_s))
story.append(Paragraph(
    "Clasifica las partes subrayadas como Ergänzung (E) o Angabe (A):",
    body_s
))
ub2b = [
    "a) Er wartet [auf seine Freundin] [seit einer Stunde] [ungeduldig].",
    "   auf seine Freundin: ___ / seit einer Stunde: ___ / ungeduldig: ___",
    "b) Sie schickt [ihrer Schwester] [ein Paket] [morgen] [per Post].",
    "   ihrer Schwester: ___ / ein Paket: ___ / morgen: ___ / per Post: ___",
]
for l in ub2b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 3: KONJUNKTIV II ══════════════════
story.append(Paragraph("Teil 3 — Konjunktiv II", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz Presente/Futuro hipotético:</b> würde + Infinitiv (forma más usada) "
    "o formas especiales: <i>wäre, hätte, könnte, müsste, dürfte, sollte.</i><br/>"
    "<b>Referenz Pasado hipotético:</b> hätte/wäre + Partizip II. "
    "Estructura: <i>Wenn ich Zeit gehabt hätte, wäre ich gekommen.</i>",
    ref_s
))
story.append(tbl_header([
    ["Tipo","Estructura","Ejemplo"],
    ["Presente hipotético","würde + Inf. / wäre / hätte","Wenn ich reich wäre, würde ich reisen."],
    ["Pasado hipotético","hätte/wäre + Part.II","Wenn er gelernt hätte, hätte er bestanden."],
    ["Wunsch presente","Ich wünschte, + KII","Ich wünschte, ich hätte mehr Zeit."],
    ["Höfliche Bitte","würden Sie / könnten Sie","Könnten Sie mir helfen?"],
], [3.5*cm, 5.5*cm, 8.8*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 3A: Was wäre, wenn...? (Präsens/Futur)", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> en el presente hipotético, la oración con <i>wenn</i> lleva "
    "Konjunktiv II, y la oración principal también: "
    "<i>Wenn ich Zeit <b>hätte</b>, <b>würde</b> ich kommen.</i> "
    "¡Nunca uses <i>würde</i> en AMBAS partes si la condición lleva <i>sein/haben</i>!",
    ojo_s
))
story.append(Paragraph("Completa con la forma correcta del Konjunktiv II:", body_s))
ub3a = [
    "a) Wenn ich mehr Geld __________ (haben), __________ ich eine Weltreise machen (würde).",
    "b) Wenn das Wetter schön __________ (sein), __________ wir ins Freibad gehen (würde).",
    "c) Er __________ (können) dir helfen, wenn er mehr Zeit __________  (haben).",
    "d) Was __________ du tun (würde), wenn du den Job verlieren __________  (würde)?",
]
for l in ub3a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,4))
story.append(Paragraph("Übung 3B: Was wäre gewesen, wenn...? (Vergangenheit)", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> en el pasado hipotético usa <b>hätte/wäre + Partizip II</b>. "
    "Con verbos de movimiento o cambio de estado → <i>wäre + Part.II</i>. "
    "Con el resto → <i>hätte + Part.II</i>.",
    ojo_s
))
story.append(Paragraph("Transforma al pasado hipotético:", body_s))
ub3b = [
    "a) Wenn ich früher aufstehe, komme ich pünktlich an.",
    "   → Wenn ich früher aufgestanden __________, __________ ich pünktlich angekommen.",
    "b) Wenn er mehr lernt, besteht er die Prüfung.",
    "   → Wenn er mehr gelernt __________, __________ er die Prüfung bestanden.",
    "c) Wenn wir schneller fahren, erreichen wir den Zug.",
    "   → Wenn wir schneller gefahren __________, __________ wir den Zug erreicht.",
]
for l in ub3b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 4: ZWEITEILIGE KONNEKTOREN ═══════
story.append(Paragraph("Teil 4 — Zweiteilige Konnektoren", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> Los conectores de doble parte unen dos elementos o ideas. "
    "Cada parte va en una posición fija dentro de la oración.",
    ref_s
))
story.append(tbl_header([
    ["Konnektor","Significado","Ejemplo"],
    ["nicht nur... sondern auch","no solo... sino también","Er ist nicht nur intelligent, sondern auch fleißig."],
    ["zwar... aber","si bien... pero","Das ist zwar teuer, aber es lohnt sich."],
    ["weder... noch","ni... ni","Er trinkt weder Kaffee noch Tee."],
    ["entweder... oder","o... o","Entweder kommst du mit, oder ich gehe allein."],
    ["sowohl... als auch","tanto... como","Sie spricht sowohl Deutsch als auch Spanisch."],
], [4*cm, 4.5*cm, 9.3*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 4A: Richtigen Konnektor wählen", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> <i>weder...noch</i> siempre es NEGATIVO (ni...ni). "
    "<i>sowohl...als auch</i> siempre es POSITIVO y ADITIVO (tanto...como). "
    "<i>zwar...aber</i> introduce una concesión (algo positivo + algo negativo).",
    ojo_s
))
story.append(Paragraph(
    "Completa con el conector adecuado:",
    body_s
))
ub4a = [
    "a) Sie ist __________ Lehrerin __________ Trainerin. (tanto... como)",
    "b) Das Konzert war __________ gut, __________ zu teuer. (si bien... pero)",
    "c) Er hat __________ seinen Bruder __________ seine Eltern angerufen. (ni... ni)",
    "d) __________ lernst du Deutsch, __________ du bleibst zu Hause. (o... o)",
    "e) Das Restaurant ist __________ günstig __________ sehr lecker. (no solo... sino también)",
]
for l in ub4a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,4))
story.append(Paragraph("Übung 4B: Sätze verbinden", ex_s))
story.append(Paragraph("Une las dos ideas con el conector indicado:", body_s))
ub4b = [
    "a) Er spricht Englisch. Er spricht Chinesisch. (sowohl... als auch)",
    "   → _______________________________________________",
    "b) Das Buch ist interessant. Es ist sehr lang. (zwar... aber)",
    "   → _______________________________________________",
    "c) Sie trinkt keinen Kaffee. Sie trinkt keinen Tee. (weder... noch)",
    "   → _______________________________________________",
]
for l in ub4b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 5: FINALSÄTZE ════════════════════
story.append(Paragraph("Teil 5 — Finalsätze: um...zu / damit / zum / für", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> Los Finalsätze expresan FINALIDAD (para qué / con qué objetivo).<br/>"
    "<b>um...zu + Inf.</b> → mismo sujeto en ambas oraciones.<br/>"
    "<b>damit + Nebensatz</b> → sujetos diferentes.<br/>"
    "<b>zum/zur + Nomen</b> → versión nominal (sin verbo).<br/>"
    "<b>für + Akk.</b> → también nominal pero más simple.",
    ref_s
))
story.append(tbl_header([
    ["Forma","Cuándo","Ejemplo"],
    ["um...zu + Inf.","mismo sujeto","Ich lerne, um die Prüfung zu bestehen."],
    ["damit + Nebensatz","sujetos distintos","Ich erkläre es, damit du es verstehst."],
    ["zum/zur + Nomen","forma nominal","Ich gehe zum Schwimmen. / zur Arbeit."],
    ["für + Akk.","nominal simple","Das ist gut für deine Gesundheit."],
], [3.5*cm, 4*cm, 10.3*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 5A: um...zu oder damit?", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> si el sujeto de las DOS oraciones es el MISMO → <i>um...zu</i>. "
    "Si son DIFERENTES → <i>damit</i>. "
    "Ej.: <i>Ich lerne, um zu bestehen.</i> (yo aprendo, yo apruebo = mismo) "
    "vs. <i>Ich erkläre es, damit SIE es versteht.</i> (yo explico, ella entiende = distintos).",
    ojo_s
))
ub5a = [
    "a) Er spart Geld. Er will ein Auto kaufen. (mismo sujeto)",
    "   → _______________________________________________",
    "b) Die Mutter kocht früh. Die Kinder sollen pünktlich essen. (distintos)",
    "   → _______________________________________________",
    "c) Ich mache Sport. Ich will gesund bleiben. (mismo sujeto)",
    "   → _______________________________________________",
    "d) Der Lehrer erklärt es langsam. Die Schüler sollen es verstehen. (distintos)",
    "   → _______________________________________________",
]
for l in ub5a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,4))
story.append(Paragraph("Übung 5B: Umformulieren → zum/zur oder für", ex_s))
story.append(Paragraph("Transforma las oraciones a la forma nominal:", body_s))
ub5b = [
    "a) Ich gehe ins Fitnessstudio, um zu trainieren.",
    "   → Ich gehe ins Fitnessstudio _______________.",
    "b) Er kauft Medikamente, um gesund zu werden.",
    "   → Er kauft Medikamente _______________.",
    "c) Sie lernt Deutsch, um zu arbeiten.",
    "   → Sie lernt Deutsch _______________.",
]
for l in ub5b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 6: DAZU / DAFÜR ═════════════════
story.append(Paragraph("Teil 6 — Konnektoren: dazu / dafür", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> <i>dazu</i> y <i>dafür</i> son pronombres adverbiales "
    "que sustituyen a construcciones con <i>um...zu</i> o <i>für + Nomen</i>.<br/>"
    "<i>dazu</i> = para eso / para ello (finalidad, adición)<br/>"
    "<i>dafür</i> = para eso / a favor de eso (finalidad o posición a favor)<br/>"
    "Ej.: <i>Ich lerne Deutsch. Dazu brauche ich viel Zeit.</i>",
    ref_s
))
story.append(Spacer(1,4))

story.append(Paragraph("Übung 6: dazu oder dafür? Ergänze.", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> <i>dazu</i> suele usarse para añadir un objetivo o medio. "
    "<i>dafür</i> expresa que estás a favor de algo o que algo sirve para un fin. "
    "En muchos contextos son intercambiables, pero <i>dafür</i> tiene también "
    "sentido de 'a cambio' o 'en compensación'.",
    ojo_s
))
ub6 = [
    "a) Ich möchte abnehmen. __________ mache ich jeden Tag Sport.",
    "b) Er will Ingenieur werden. Er studiert __________ sehr hart.",
    "c) Das Medikament ist gut __________, Kopfschmerzen zu lindern.",
    "d) Wir wollen ins Ausland reisen. __________ sparen wir schon seit Monaten.",
    "e) Sie ist __________, mehr Frauen in der Politik zu haben.",
]
for l in ub6:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,8))

# ══════════════ TEIL 7: KOMMUNIKATION ═════════════════
story.append(Paragraph("Teil 7 — Kommunikation: Zustimmen / Widersprechen / Differenzieren", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> En debates y comentarios escritos u orales en alemán "
    "se usan fórmulas específicas para expresar acuerdo, desacuerdo o matiz.",
    ref_s
))
story.append(tbl_header([
    ["Zustimmen ✅","Widersprechen ❌","Differenzieren ↔️"],
    ["Das stimmt (völlig).","Das sehe ich anders.","Einerseits..., andererseits..."],
    ["Ich bin derselben Meinung.","Ich bin anderer Meinung.","Es kommt darauf an, ob..."],
    ["Du hast völlig Recht.","Das ist nicht ganz richtig.","Es ist zwar..., aber..."],
    ["Absolut! / Genau!","Im Gegenteil!","Ich würde das differenzierter sehen."],
    ["Das finde ich auch.","Das stimmt so nicht.","Das hängt davon ab, dass..."],
], [5.8*cm, 5.8*cm, 6.2*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 7A: Richtig reagieren", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> para <i>widersprechen</i> evita respuestas agresivas. "
    "Usa <i>'Ich sehe das etwas anders...'</i> en lugar de <i>'Das ist falsch!'</i> "
    "— especialmente en contexto formal o escrito.",
    ojo_s
))
story.append(Paragraph(
    "Lee cada afirmación y escribe una reacción usando la función indicada:",
    body_s
))
ub7a = [
    "a) These: 'Social Media ist gefährlich für Jugendliche.'",
    "   Zustimmen: _______________________________________________",
    "b) These: 'Homeoffice ist produktiver als Büroarbeit.'",
    "   Widersprechen: _______________________________________________",
    "c) These: 'Sport ist die beste Medizin.'",
    "   Differenzieren: _______________________________________________",
]
for l in ub7a:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 8: WORTFAMILIEN ══════════════════
story.append(Paragraph("Teil 8 — Wortfamilien", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> Una Wortfamilie (familia de palabras) agrupa todas las "
    "palabras derivadas de una misma raíz. Reconocer la raíz ayuda a deducir "
    "el significado de palabras desconocidas.",
    ref_s
))
story.append(tbl_header([
    ["Raíz","Sustantivo","Verbo","Adjetivo (+)","Adjetivo (-)"],
    ["-verantwort-","die Verantwortung","verantworten","verantwortungsvoll","verantwortungslos"],
    ["-arbeit-","die Arbeit","arbeiten","arbeitsam","arbeitslos"],
    ["-gesund-","die Gesundheit","(sich erholen)","gesund","ungesund"],
    ["-erfolg-","der Erfolg","Erfolg haben","erfolgreich","erfolglos"],
], [2.8*cm, 4.5*cm, 3.8*cm, 4*cm, 4*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 8A: Wortfamilie ergänzen", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> los sufijos más comunes en alemán: "
    "<i>-ung</i> (sustantivo f.), <i>-heit/-keit</i> (sustantivo f.), "
    "<i>-lich/-ig</i> (adjetivo positivo), <i>-los</i> (adjetivo negativo = sin...).",
    ojo_s
))
story.append(Paragraph("Completa la tabla con las formas correctas:", body_s))
story.append(tbl_header([
    ["Raíz","Sustantivo","Verbo","Adj. positivo","Adj. negativo"],
    ["-kreativ-","___________","___________","kreativ","___________"],
    ["-frei-","die Freiheit","befreien","___________","___________"],
    ["-möglich-","die Möglichkeit","ermöglichen","___________","unmöglich"],
    ["-hoffnung-","die Hoffnung","hoffen","hoffnungsvoll","___________"],
], [2.8*cm, 4.5*cm, 3.8*cm, 4*cm, 4*cm]))

story.append(Spacer(1,6))
story.append(Paragraph("Übung 8B: Richtiges Wort einsetzen", ex_s))
story.append(Paragraph(
    "Elige la palabra correcta de la familia <b>-verantwort-</b>:",
    body_s
))
ub8b = [
    "a) Er übernimmt keine ___________. Er ist sehr ___________.",
    "   (Verantwortung / verantwortungslos / verantwortungsvoll)",
    "b) Als Chef muss man sich für seine Entscheidungen ___________.",
    "   (verantworten / Verantwortung / verantwortlich)",
    "c) Sie ist eine sehr ___________ Mitarbeiterin.",
    "   (verantwortungsvolle / Verantwortung / verantworten)",
]
for l in ub8b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 9: VORSTELLUNGSGESPRÄCH ══════════
story.append(Paragraph("Teil 9 — Vorstellungsgespräch", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> En una entrevista de trabajo en alemán se espera "
    "un lenguaje formal, estructurado y positivo. "
    "Debes mencionar: Stärken, Schwächen (formuladas positivamente), "
    "Berufserfahrung, Gehaltsvorstellungen y berufliche Ziele.",
    ref_s
))
story.append(tbl_header([
    ["Tema","Redemittel útiles"],
    ["Stärken (fortalezas)","Zu meinen Stärken gehört... / Ich bin besonders gut in..."],
    ["Schwächen","An mir arbeite ich noch an... / Ich versuche, ... zu verbessern."],
    ["Erfahrung","Ich habe X Jahre Erfahrung in... / Ich habe bereits bei ... gearbeitet."],
    ["Motivation","Ich interessiere mich für diese Stelle, weil... / Mein Ziel ist es,..."],
    ["Gehalt","Meine Gehaltsvorstellung liegt bei... / Ich bin verhandlungsbereit."],
    ["Fragen stellen","Welche Entwicklungsmöglichkeiten gibt es? / Wie ist das Team aufgestellt?"],
], [4.5*cm, 13.3*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 9A: Richtige Antwort formulieren", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> nunca digas una debilidad real sin transformarla en algo positivo. "
    "Ej.: en lugar de <i>'Ich bin unorganisiert'</i> di "
    "<i>'Ich arbeite daran, mein Zeitmanagement zu verbessern.'</i>",
    ojo_s
))
story.append(Paragraph(
    "Responde a las siguientes preguntas de entrevista con frases completas en alemán:",
    body_s
))
ub9a = [
    "a) Warum möchten Sie bei uns arbeiten?",
    "   → _______________________________________________",
    "b) Was sind Ihre größten Stärken?",
    "   → _______________________________________________",
    "c) Wo sehen Sie sich in fünf Jahren?",
    "   → _______________________________________________",
    "d) Was sind Ihre Gehaltsvorstellungen?",
    "   → _______________________________________________",
]
for l in ub9a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,6))
story.append(Paragraph("Übung 9B: Formell oder informell?", ex_s))
story.append(Paragraph(
    "Marca con ✅ las frases apropiadas para una entrevista formal y con ❌ las inapropiadas:",
    body_s
))
ub9b = [
    "___ a) 'Ich will viel Geld verdienen.'",
    "___ b) 'Meine Gehaltsvorstellung liegt bei 3.000 Euro brutto.'",
    "___ c) 'Der Job ist cool, ich mach das.'",
    "___ d) 'Ich bringe Erfahrung im Bereich Marketing mit.'",
    "___ e) 'Ich bin super gut und alle mögen mich.'",
    "___ f) 'Zu meinen Stärken gehören Teamfähigkeit und Zuverlässigkeit.'",
]
for l in ub9b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 10: WELCHES VERB PASST NICHT ═════
story.append(Paragraph("Teil 10 — Welches Verb passt nicht? (Kollokationen)", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> Las colocaciones (Kollokationen) son combinaciones fijas "
    "de verbo + sustantivo que debes aprender juntas. "
    "No se pueden traducir literalmente.",
    ref_s
))
story.append(tbl_header([
    ["Sustantivo","Verbos que combinan","NO combina"],
    ["Verantwortung","tragen, übernehmen, haben","*machen"],
    ["einen Auftrag","erfüllen, erhalten, geben","*nehmen"],
    ["eine Entscheidung","treffen, fällen","*machen (informal)"],
    ["Fortschritte","machen, erzielen","*haben"],
    ["einen Fehler","machen, begehen","*tun"],
], [4*cm, 6*cm, 4.5*cm], hdr_color=colors.HexColor('#1565C0')))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 10A: Welches Verb passt nicht?", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> en alemán, los verbos no son siempre intercambiables con el mismo sustantivo. "
    "Aprende las combinaciones fijas como vocabulario.",
    ojo_s
))
story.append(Paragraph("Tacha el verbo que NO combina correctamente:", body_s))
ub10a = [
    "a) Verantwortung: tragen / übernehmen / machen / haben",
    "b) eine Entscheidung: treffen / fällen / geben / machen",
    "c) Fortschritte: machen / erzielen / tragen / erreichen",
    "d) einen Fehler: machen / begehen / erhalten / zugeben",
    "e) Kontakt: aufnehmen / halten / machen / verlieren",
]
for l in ub10a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,6))
story.append(Paragraph("Übung 10B: Richtige Kollokation einsetzen", ex_s))
story.append(Paragraph("Completa con el verbo correcto:", body_s))
ub10b = [
    "a) Als Teamleiter muss man viel Verantwortung __________ (tragen/machen).",
    "b) Wir haben endlich eine Entscheidung __________. (getroffen/gemacht)",
    "c) Er hat große Fortschritte in Deutsch __________. (erzielt/gehabt)",
    "d) Sie hat sofort Kontakt mit dem Kunden __________. (aufgenommen/gemacht)",
]
for l in ub10b:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 11: SOZIALE NETZWERKE ════════════
story.append(Paragraph("Teil 11 — Redemittel: Soziale Netzwerke", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> Para comentar en redes sociales en alemán se usan "
    "expresiones específicas para dar opinión, expresar intención, duda o reserva.",
    ref_s
))
story.append(tbl_header([
    ["Función","Expresión"],
    ["Opinión / atracción","Es würde mich reizen, ... zu + Inf."],
    ["Intención firme","Ich habe mir (fest) vorgenommen, ... zu + Inf."],
    ["Duda / reserva","Mir scheint ... zu sein / Ich bezweifle, dass..."],
    ["Intención concreta","Ich habe in der Tat vor, ... zu + Inf."],
    ["Objetivo","Mein Ziel ist es, ... zu + Inf."],
    ["Disposición","Prinzipiell hätte ich Lust, ... zu + Inf."],
], [5*cm, 12.8*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 11: Sätze formulieren", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> todas estas expresiones van seguidas de <i>zu + Infinitiv</i> al final. "
    "Si hay un verbo separable, el <i>zu</i> va en el medio: <i>aufzupassen, anzufangen.</i>",
    ojo_s
))
story.append(Paragraph(
    "Forma oraciones completas usando la expresión indicada:",
    body_s
))
ub11 = [
    "a) (Es würde mich reizen) / Fallschirmspringen ausprobieren",
    "   → _______________________________________________",
    "b) (Ich habe mir vorgenommen) / mehr Sport machen",
    "   → _______________________________________________",
    "c) (Mein Ziel ist es) / Deutsch fließend sprechen",
    "   → _______________________________________________",
    "d) (Mir scheint) / das Risiko zu hoch sein",
    "   → _______________________________________________",
]
for l in ub11:
    story.append(Paragraph(l, item_s))

story.append(PageBreak())

# ══════════════ TEIL 12: WORTSCHATZ GESUNDHEIT ════════
story.append(Paragraph("Teil 12 — Wortschatz: Gesundheit & Sport", sec_s))
story.append(hr())

story.append(Paragraph(
    "📖 <b>Referenz:</b> Vocabulario clave del campo temático Gesundheit & Sport "
    "trabajado en el texto del Dr. Mertens.",
    ref_s
))
story.append(tbl_header([
    ["Wort","Artikel","Significado","Ejemplo"],
    ["Papierkorb","der","papelera","Lauf zum Papierkorb!"],
    ["stärken","—","fortalecer","Sport stärkt die Muskeln."],
    ["Ausdauer","die","resistencia / perseverancia","Die Ausdauer ist wichtig beim Laufen."],
    ["Kreislauf","der","circulación sanguínea","Sport aktiviert den Kreislauf."],
    ["Koordination","die","coordinación","Radfahren verbessert die Koordination."],
    ["Fettabbau","der","quema de grasa","Sport fördert den Fettabbau."],
], [3.5*cm, 2.5*cm, 4.5*cm, 7.3*cm]))
story.append(Spacer(1,6))

story.append(Paragraph("Übung 12A: Lückentext", ex_s))
story.append(Paragraph(
    "👁️ <b>Ojo:</b> recuerda el artículo de cada sustantivo — es parte esencial "
    "del vocabulario en alemán. Aprende siempre: <i>der/die/das + Wort.</i>",
    ojo_s
))
story.append(Paragraph(
    "Completa con la palabra correcta del recuadro: "
    "<b>Ausdauer / Kreislauf / Fettabbau / stärken / Koordination / Papierkorb</b>",
    body_s
))
ub12a = [
    "a) Regelmäßiges Schwimmen kann Ihre Muskeln __________ und Ihren __________ aktivieren.",
    "b) Radfahren ist ideal, um die __________ zu verbessern und gleichzeitig den __________ zu fördern.",
    "c) Ohne __________ schafft man keinen Marathon.",
    "d) Der Autor nennt das Laufen zum __________ als einfaches Alltagsbeispiel.",
]
for l in ub12a:
    story.append(Paragraph(l, item_s))

story.append(Spacer(1,6))
story.append(Paragraph("Übung 12B: Freie Produktion — Mini-Kommentar", ex_s))
story.append(Paragraph(
    "Escribe 4-5 oraciones sobre los beneficios del deporte usando al menos "
    "<b>3 palabras</b> del vocabulario de arriba + <b>1 Finalsatz</b> (um...zu o damit):",
    body_s
))
for _ in range(6):
    story.append(Paragraph("_______________________________________________________________", small_s))

story.append(Spacer(1,10))
story.append(hr())
story.append(Spacer(1,4))
story.append(Paragraph(
    "💪 Viel Erfolg! Wenn du fertig bist, schick mir deine Antworten — wir korrigieren zusammen! 😊",
    small_s
))

doc.build(story)
print("PDF Teil 3 generado correctamente.")
