from flask import Flask, render_template, request, jsonify
import random
import re
import os

app = Flask(__name__)

class TextHumanizer:
    def __init__(self):
        # Vocabulary substitutions (Spanish)
        self.synonyms = {
            "sin embargo": ["no obstante", "por el contrario", "a pesar de esto", "con todo"],
            "por lo tanto": ["por consiguiente", "en consecuencia", "así pues", "de ahí que"],
            "además": ["adicionalmente", "por otra parte", "también", "asimismo"],
            "importante": ["crucial", "fundamental", "esencial", "relevante"],
            "mostrar": ["demostrar", "evidenciar", "revelar", "indicar"],
            "usar": ["utilizar", "emplear", "aplicar", "hacer uso de"],
            "hacer": ["realizar", "efectuar", "llevar a cabo", "crear"],
            "ayudar": ["asistir", "apoyar", "facilitar", "colaborar"],
            "necesitar": ["requerir", "demandar", "precisar", "solicitar"],
            "encontrar": ["descubrir", "identificar", "determinar", "localizar"],
            "bueno": ["efectivo", "beneficioso", "favorable", "positivo"],
            "malo": ["negativo", "perjudicial", "dañino", "adverso"],
            "muchos": ["numerosos", "múltiples", "varios", "diversos"],
            "muy": ["extremadamente", "altamente", "sumamente", "notablemente"],
            "puede": ["es capaz de", "tiene la capacidad de", "logra"],
            "debe": ["debería", "es necesario que", "conviene"],
            "implementación": ["aplicación", "ejecución", "despliegue", "puesta en marcha"],
            "artificial": ["sintético", "simulado", "creado", "generado"],
            "inteligencia": ["capacidad cognitiva", "razonamiento", "intelecto", "destreza"],
            "educación": ["enseñanza", "formación", "instrucción", "aprendizaje"],
            "ha": ["ha mostrado", "ha evidenciado", "ha demostrado", "ha exhibido"],
            "mostrado": ["demostrado", "evidenciado", "revelado", "exhibido"],
            "significativo": ["considerable", "notable", "relevante", "importante"],
            "mejoras": ["avances", "progresos", "desarrollos", "mejoramientos"],
            "estudiante": ["alumno", "aprendiz", "estudioso", "académico"],
            "aprendizaje": ["formación", "educativo", "instrucción", "estudio"],
            "resultados": ["logros", "consecuencias", "efectos", "alcances"],
            "en": ["dentro de", "durante", "a lo largo de", "en el contexto de"],
            "de": ["sobre", "referente a", "concerniente a", "respecto a"],
            "y": ["así como", "junto con", "además de", "también"],
            "también": ["además", "asimismo", "por otra parte", "igualmente"],
            "para": ["con el fin de", "con el objetivo de", "a fin de", "con miras a"],
            "que": ["el cual", "el que", "cuyo", "el cual"],
            "este": ["dicho", "mencionado", "señalado", "referido"],
            "esta": ["dicha", "mencionada", "señalada", "referida"],
            "estos": ["dichos", "mencionados", "señalados", "referidos"],
            "estas": ["dichas", "mencionadas", "señaladas", "referidas"],
            "todo": ["la totalidad de", "el conjunto de", "la integridad de", "la completitud de"],
            "todos": ["la totalidad de", "el conjunto de", "todos y cada uno de"],
            "cada": ["cada uno de", "todo", "cualquier"],
            "entre": ["dentro de", "en medio de", "en el interior de"],
            "sobre": ["acerca de", "respecto a", "en relación con", "tocante a"],
            "como": ["de la manera que", "del modo que", "a modo de"],
            "donde": ["en el cual", "en el lugar que", "en el sitio que"],
            "cuando": ["en el momento en que", "al tiempo que", "mientras"],
            "por": ["a causa de", "debido a", "gracias a", "en razón de"],
            "con": ["junto a", "mediante", "a través de", "por medio de"],
            "sin": ["carente de", "ausente de", "falto de"],
            "más": ["mayor cantidad de", "un mayor número de", "adicional"],
            "menos": ["menor cantidad de", "un menor número de", "reducido"],
            "gran": ["considerable", "importante", "significativo", "notable"],
            "grande": ["considerable", "importante", "significativo", "notable"],
            "pequeño": ["reducido", "diminuto", "escaso", "limitado"],
            "nuevo": ["reciente", "moderno", "actual", "novedoso"],
            "viejo": ["antiguo", "obsoleto", "desactualizado", "antiguo"],
            "mejor": ["superior", "óptimo", "excelente", "idóneo"],
            "peor": ["inferior", "deficiente", "inadecuado", "defectuoso"],
            "siempre": ["permanentemente", "constantemente", "invariablemente"],
            "nunca": ["jamás", "bajo ningún concepto", "en ningún caso"],
            "a veces": ["ocasionalmente", "en ocasiones", "a ratos"],
            "generalmente": ["comúnmente", "frecuentemente", "habitualmente"],
            "frecuentemente": ["a menudo", "con frecuencia", "regularmente"],
            "principalmente": ["fundamentalmente", "básicamente", "esencialmente"],
            "básicamente": ["fundamentalmente", "esencialmente", "principalmente"],
            "realmente": ["verdaderamente", "efectivamente", "ciertamente"],
            "simplemente": ["únicamente", "solamente", "tan solo"],
            "solamente": ["únicamente", "simplemente", "tan solo"],
            "únicamente": ["solamente", "simplemente", "tan solo"],
        }
        
        # Sentence starters to add variety (Spanish)
        self.sentence_starters = [
            "Cabe destacar que",
            "Interesantemente,",
            "Notablemente,",
            "Significativamente,",
            "En este contexto,",
            "Desde esta perspectiva,",
            "Como se mencionó anteriormente,",
            "Se evidencia que",
        ]
        
        # Transitional phrases (Spanish)
        self.transitions = [
            "a la luz de esto",
            "dadas estas circunstancias",
            "teniendo esto en cuenta",
            "considerando lo anterior",
            "con esto en mente",
        ]
    
    def replace_synonyms(self, text):
        """Replace words with synonyms to vary vocabulary"""
        words = text.split()
        result = []
        for word in words:
            lower_word = word.lower().strip(".,!?;:")
            if lower_word in self.synonyms and random.random() < 0.7:
                synonym = random.choice(self.synonyms[lower_word])
                # Preserve capitalization
                if word[0].isupper():
                    synonym = synonym.capitalize()
                # Preserve punctuation
                punct = word[-1] if word[-1] in ".,!?;:" else ""
                result.append(synonym + punct)
            else:
                result.append(word)
        return " ".join(result)
    
    def vary_sentence_structure(self, text):
        """Vary sentence structure by combining or splitting sentences"""
        sentences = re.split(r'(?<=[.!?])\s+', text)
        result = []
        
        for i, sentence in enumerate(sentences):
            if len(sentence) > 80 and random.random() < 0.5:
                # Split long sentences
                mid_point = len(sentence) // 2
                split_point = sentence.find(",", mid_point - 20, mid_point + 20)
                if split_point != -1:
                    part1 = sentence[:split_point + 1].strip()
                    part2 = sentence[split_point + 1:].strip()
                    if part2[0].islower():
                        part2 = part2[0].upper() + part2[1:]
                    result.append(part1)
                    result.append(part2)
                    continue
            result.append(sentence)
        
        return " ".join(result)
    
    def add_natural_elements(self, text):
        """Add natural language elements"""
        sentences = re.split(r'(?<=[.!?])\s+', text)
        result = []
        
        for i, sentence in enumerate(sentences):
            # Occasionally add sentence starters
            if i > 0 and random.random() < 0.3:
                starter = random.choice(self.sentence_starters)
                sentence = starter + " " + sentence[0].lower() + sentence[1:]
            
            # Occasionally add transitions
            if i > 0 and random.random() < 0.2:
                transition = random.choice(self.transitions)
                sentence = transition + ", " + sentence[0].lower() + sentence[1:]
            
            result.append(sentence)
        
        return " ".join(result)
    
    def adjust_sentence_length(self, text):
        """Adjust sentence length variation"""
        sentences = re.split(r'(?<=[.!?])\s+', text)
        result = []
        
        for sentence in sentences:
            words = sentence.split()
            if len(words) > 20 and random.random() < 0.5:
                # Add commas to break up long sentences
                mid = len(words) // 2
                words[mid] = words[mid] + ","
                sentence = " ".join(words)
            result.append(sentence)
        
        return " ".join(result)
    
    def humanize(self, text, intensity="medium"):
        """Main humanization function"""
        if not text or len(text.strip()) < 10:
            return text
        
        # Apply transformations based on intensity
        if intensity == "low":
            text = self.replace_synonyms(text)
        elif intensity == "medium":
            text = self.replace_synonyms(text)
            text = self.vary_sentence_structure(text)
            text = self.add_natural_elements(text)
        elif intensity == "high":
            text = self.replace_synonyms(text)
            text = self.vary_sentence_structure(text)
            text = self.add_natural_elements(text)
            text = self.adjust_sentence_length(text)
        
        return text

humanizer = TextHumanizer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/humanize', methods=['POST'])
def humanize():
    data = request.get_json()
    text = data.get('text', '')
    intensity = data.get('intensity', 'medium')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    humanized_text = humanizer.humanize(text, intensity)
    
    return jsonify({
        'original': text,
        'humanized': humanized_text,
        'intensity': intensity
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
