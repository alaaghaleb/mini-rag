from abc import ABC, abstractclassmethod

class LLMIntreface(ABC):

    @abstractclassmethod
    def set_generation_model(self, model_id: str):
        pass

    @abstractclassmethod
    def set_embedding_model(self, model_id: str, embedding_size: int):
        pass

    @abstractclassmethod
    def generate_text(self, prompt: str, max_output_tokens: int,
                            temperature: float = None):
            pass

    @abstractclassmethod
    def embed_text(self, text: str, document_type: str):
        pass

    @ abstractclassmethod
    def construct_prompt(self, prompt: str, role: str):
        pass