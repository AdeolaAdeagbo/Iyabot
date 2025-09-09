# test_llama_cpu.py
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

# Path to your local Llama model folder
model_path = "./Llama-2-7b-chat-hf"  # adjust if your folder name is different

# Load tokenizer and model on CPU
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path, device_map={"": "cpu"})

# Create a text generation pipeline
generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    device=-1  # -1 means CPU
)

# Example conversation
user_input = "Hello Iyabot! Can you introduce yourself?"
output = generator(user_input, max_new_tokens=100, do_sample=True, temperature=0.7)

print("Llama says:", output[0]["generated_text"])


