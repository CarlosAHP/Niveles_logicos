from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

class BioGPTModel:
    def __init__(self, model_name="microsoft/BioGPT", device=None):
        self.model_name = model_name
        self.device = device if device else ("cuda" if torch.cuda.is_available() else "cpu")
        print(f"Cargando modelo {model_name} en {self.device}...")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name).to(self.device)

    def generate(self, prompt, level='balanced', max_length=200):
        """
        Genera una respuesta basada en el nivel lógico elegido:
        - precise: Respuesta precisa.
        - balanced: Respuesta equilibrada.
        - creative: Respuesta creativa.
        """
        # Ajustar el prompt según el nivel
        if level == 'precise':
            prompt = f"Responde de forma precisa y técnica sobre: {prompt}"
        elif level == 'balanced':
            prompt = f"Responde de forma equilibrada, con contexto y detalle sobre: {prompt}"
        elif level == 'creative':
            prompt = f"Responde de forma creativa y explicativa con ejemplos sobre: {prompt}"
        else:
            prompt = f"Responde de forma equilibrada: {prompt}"  # Default a balanced

        # Tokenizar y generar respuesta
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        outputs = self.model.generate(
            **inputs,
            max_length=max_length,
            do_sample=True,
            temperature=0.6,  # Reducido para respuestas más coherentes
            top_p=0.85        # Limitar el top_p para mejor control sobre las respuestas
        )
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
