from model.bio_gpt_model import BioGPTModel

class ResponseHandler:
    def __init__(self):
        self.model = BioGPTModel()

    def get_response(self, user_input, level='balanced'):
        """
        Genera una respuesta médica basada en el nivel lógico elegido.
        """
        response = self.model.generate(user_input, level=level)
        return response
