"""Dictionary markers for RQ3 (opportunity vs risk framing). Regexes are applied to
lower-cased title + abstract. Precision was audited manually (see data/marker_audit.csv)."""
MARKERS = [
    # label, regex, group
    ("Feedback on writing", r"\bfeedback\b", "Opportunity"),
    ("Efficiency / productivity", r"\befficien|\bproductiv|time[- ]saving|saves? time", "Opportunity"),
    ("Language support / EFL", r"\befl\b|\besl\b|non-native|second language|english as a (?:foreign|second)|\bl2\b", "Opportunity"),
    ("Idea generation / brainstorming", r"brainstorm|idea generation|generat(?:e|ing) ideas|ideation", "Opportunity"),
    ("Hallucination / fabricated refs", r"hallucinat|fabricat|fake (?:references|citations)|non-existent (?:references|citations)", "Risk"),
    ("Over-reliance / critical thinking", r"over-?relian|overdependen|over-dependen|excessive (?:reliance|dependence)|cognitive (?:offloading|atrophy)|deskill|(?:reduc|declin|undermin|erod|impair|hinder|diminish|weaken|los)\w* (?:(?:of|in|students'?|their) )?critical thinking", "Risk"),
    ("Plagiarism / cheating", r"plagiar|cheat", "Risk"),
    ("Detection of AI text", r"detector|detection tool|ai[- ]generated text|detect(?:ing|ion of) ai", "Risk"),
    ("Authorship / disclosure", r"authorship|disclos|acknowledg(?:e|ing|ment) (?:the )?use", "Governance"),
    ("Policy / guidelines", r"\bpolic(?:y|ies)\b|guideline", "Governance"),
]
NOVICE = r"\bstudents?\b|novice|early[- ]career|doctoral|ph\.?d\.? (?:students?|candidates?)|postgraduate|graduate students?|undergraduate|first-time authors?"
