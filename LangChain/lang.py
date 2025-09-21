from transformers import AutoModelForCausalLM, AutoTokenizer
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_huggingface import HuggingFacePipeline
import torch

# # 1. Load tokenizer and model
# model_id = "liquid/lfm2-1.2b"
# tokenizer = AutoTokenizer.from_pretrained(model_id)
# model = AutoModelForCausalLM.from_pretrained(
#     model_id,
#     torch_dtype="auto",
#     device_map="auto",  # or "cpu"
# )

# # 2. Build the pipeline for text generation
# from transformers import pipeline
# hf_pipe = pipeline(
#     task="text-generation",
#     model=model,
#     tokenizer=tokenizer,
#     device_map="auto",
# )

# 3. Wrap in LangChain
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",   # custom endpoint
    api_key="not-needed",                 # some backends ignore this
    model="liquid/lfm2-1.2b",
    temperature=0.7,
)


# 4. Run an example
response = llm.invoke("Explain Newton's laws of motion in simple terms.")
print(response.content)
