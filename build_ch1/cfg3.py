from ov import V
# anchors (audio time, seconds) from ElevenLabs Scribe word timestamps of the final Ch2 mp3
A = dict(experienced=3.26, nikaal=4.84, ai_prod=5.66, lagana=7.12, nayi=8.64, behad=9.48, costly=9.94, problem=10.32,
         ai_w=13.16, low=18.6, superf=19.5, polished=22.1, line0=24.95, factually=26.3, galat=26.88, logic=27.56,
         y2026a=29.56, aur_bhi=32.36, prob_in=67.2, prob_out=70.0,
         d_ai=84.72, d_req=87.14, d_arch=88.78, d_biz=89.86, d_int=91.7, d_x=92.24, d_human=93.18, d_text=94.3)

def card(fn, a_in, a_out, c0, land, val, over, caption, source):
    return dict(fn=fn, t_in=V(a_in), t_out=V(a_out), p_in=V(a_in), c0=V(c0), land=V(land), p_out=V(a_out), val=val,
                over=over, caption=caption, source=source)

S = dict(cards=[
    card('sonar_53_percent_headline.png', 34.9, 47.3, 35.8, 36.8, 53, None,
         ['of developers say AI writes code that', 'looks correct but hides defects'], 'SONARSOURCE · 12 FEB 2026'),
    card('sonar_40_percent_headline.png', 47.7, 58.05, 47.7, 48.64, 40, 'OVER',
         ['say AI adds unnecessary or duplicate', 'code and increases technical debt'], 'SONARSOURCE · 12 FEB 2026'),
    card('sonar_96_percent_headline.png', 58.5, 66.7, 58.86, 59.86, 96, None,
         ['do not fully trust AI-generated code'], 'SONARSOURCE · 8 JAN 2026'),
    card('gitlab_82_percent_headline.png', 70.3, 83.65, 72.46, 73.46, 82, None,
         ['report AI code risks a new kind of', 'technical debt their organisations', 'cannot manage yet'], 'GITLAB · 23 JUN 2026'),
])
