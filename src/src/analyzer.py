import spacy

def get_optimized_pipeline():
    """Inicializa spaCy e inyecta reglas deterministas antes del NER estadístico."""
    nlp = spacy.load('es_core_news_sm')
    if "entity_ruler" not in nlp.pipe_names:
        ruler = nlp.add_pipe("entity_ruler", before="ner")
       
        patterns = [
            {"label": "LOC", "pattern": [
                {"LOWER": "portal"}, 
                {"LOWER": {"IN": ["de", "del"]}}, 
                {"LOWER": {"IN": ["la", "los"]}, "OP": "?"}, 
                {"TEXT": {"REGEX": r"^\d+$|^[a-zA-Záéíóú]+$"}}
            ]},
            {"label": "LOC", "pattern": [
                {"LOWER": {"IN": ["cll", "calle", "av", "avenida", "cra", "carrera"]}}, 
                {"TEXT": {"REGEX": r"^\d+[a-zA-Z]?$|^[a-zA-Záéíóú]+$"}}
            ]}
        ]
        ruler.add_patterns(patterns)
    return nlp

def analyze_data(data):
    """Procesa el texto plano y consolida las frecuencias de entidades de localización."""
    nlp = get_optimized_pipeline()
    issues = {}
    for text in data:
        if not text.strip():
            continue
        doc = nlp(text)
        for ent in doc.ents:
            if ent.label_ == 'LOC':
                location = ent.text.strip()
                if location not in issues:
                    issues[location] = 0
                issues[location] += 1
    return issues