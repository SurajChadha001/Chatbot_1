import os
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from PIL import Image
import numpy as np
import time

class TextGenerator:
    def __init__(self):
        # Using a smaller model for text generation
        self.model_name = "gpt2"
        print(f"Loading text generation model: {self.model_name}")
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
            print("Text model loaded successfully")
        except Exception as e:
            print(f"Error loading text model: {e}")
            # Fallback to simple response generation
            self.tokenizer = None
            self.model = None
    
    def generate(self, prompt):
        if self.model is None or self.tokenizer is None:
            # Fallback mode - simple responses
            responses = [
                "I'm a simple chatbot. My ML models aren't fully loaded.",
                "That's an interesting question! I wish I could process it with my full ML capabilities.",
                "I understand you're asking about something. In demo mode, I can only provide simple responses.",
                "Thanks for your message! In a full implementation, I would generate a thoughtful response."
            ]
            return np.random.choice(responses)
        
        try:
            inputs = self.tokenizer(prompt, return_tensors="pt")
            outputs = self.model.generate(
                inputs["input_ids"],
                max_length=100,
                num_return_sequences=1,
                temperature=0.7,
                top_p=0.9,
                do_sample=True
            )
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Remove the prompt from the response if it appears at the beginning
            if response.startswith(prompt):
                response = response[len(prompt):].strip()
            return response
        except Exception as e:
            print(f"Error generating text: {e}")
            return "I encountered an error generating a response. Please try again."

class ImageGenerator:
    def __init__(self):
        # In a real implementation, we would load a proper image generation model
        # For this demo, we'll create simple colored images
        self.image_dir = os.path.join('static', 'generated_images')
        os.makedirs(self.image_dir, exist_ok=True)
    
    def generate(self, prompt):
        try:
            # Create a simple colored image based on the hash of the prompt
            hash_value = hash(prompt) % 255
            r = (hash_value * 13) % 255
            g = (hash_value * 23) % 255
            b = (hash_value * 37) % 255
            
            # Create a simple gradient image
            width, height = 512, 512
            image = Image.new('RGB', (width, height), color=(r, g, b))
            pixels = image.load()
            
            # Add some variation based on the prompt
            for i in range(width):
                for j in range(height):
                    r_val = (r + i // 4) % 255
                    g_val = (g + j // 4) % 255
                    b_val = (b + (i + j) // 8) % 255
                    pixels[i, j] = (r_val, g_val, b_val)
            
            # Save the image
            timestamp = int(time.time())
            filename = f"generated_{timestamp}.png"
            filepath = os.path.join(self.image_dir, filename)
            image.save(filepath)
            
            # Return the relative path to the image
            return os.path.join('generated_images', filename)
        except Exception as e:
            print(f"Error generating image: {e}")
            return None