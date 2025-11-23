# AI Workflow Repo: An Interactive LangChain Tutorial

Welcome to **AI Workflow Repo**! This repository is designed as a hands-on tutorial for learners who want to understand and experiment with modern AI agent workflows using [LangChain](https://github.com/langchain-ai/langchain), [LangGraph](https://github.com/langchain-ai/langgraph), and popular transformer-based models.

Here, you'll find practical code samples, notebook workflows, and step-by-step guides to help you learn about:

- Building chatbots with transformer models
- Designing chains and workflows for AI agents
- Using structured outputs and output parsers
- Implementing stateful and stateless conversational agents
- Leveraging retrievers for information extraction

---

## Table of Contents

- [Getting Started](#getting-started)
- [Core Concepts](#core-concepts)
  - [LangChain Basics](#langchain-basics)
  - [Chains and Parsers](#chains-and-parsers)
  - [Chatbots](#chatbots)
  - [Structured Output](#structured-output)
  - [Retrievers](#retrievers)
  - [LangGraph Workflows](#langgraph-workflows)
- [Tutorials & Examples](#tutorials--examples)
- [Resources](#resources)
- [Contributing](#contributing)

---

## Getting Started

- Clone the repo:  
  ```bash
  git clone https://github.com/harsh-mahobia/psychic-couscous.git
  cd psychic-couscous
  ```
- Install dependencies (see each example for specific requirements, usually `langchain`, `transformers`, etc.)
- Run any script or notebook directly; no strict config is required for most examples.

---

## Core Concepts

### LangChain Basics

LangChain lets you build sophisticated AI agents by connecting models, prompts, and output parsers.  
See [`LangChain/python.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/python.py) for a basic example using HuggingFace's Inference API to count letters in a string.

### Chains and Parsers

Learn to build chains combining prompts, models, and parsers.  
Check out [`LangChain/Chains/simple_chain.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/Chains/simple_chain.py) for a chain that generates facts about animals.

Explore output parsing with JSON and string formats in [`LangChain/OutputParser/json.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/OutputParser/json.py).

### Chatbots

Try different chatbot architectures:
- [`LangChain/transformers/main.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/transformers/main.py): BlenderBot-powered CLI chatbot.
- [`LangChain/Messages/cli_chatbot2.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/Messages/cli_chatbot2.py): Stateful chatbot with role-based messaging.
- [`LangChain/Messages/cli_chatbot3.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/Messages/cli_chatbot3.py): Error-handling and improved history.

### Structured Output

Learn to use Python `TypedDict` for structured model outputs:
- [`LangChain/StructuredOutput/typedDic.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/StructuredOutput/typedDic.py)
- [`LangChain/StructuredOutput/with_stru_out.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/StructuredOutput/with_stru_out.py)

### Retrievers

Understand how retrievers work for fetching data from various sources:
- [`LangChain/RAG/retrievers/note.txt`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/RAG/retrievers/note.txt): Notes and examples of retriever types.

### LangGraph Workflows

Explore graph-based agent workflows:
- **BMI Calculator (Sequential):**  
  - [Notebook example](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangGraph/workflows/seq/with_llm.ipynb): Step-by-step graph workflow using an LLM for BMI calculation.
  - [No LLM BMI workflow](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangGraph/workflows/seq/no_llm.ipynb): Pure Python workflow.
- **Cricket Match Stats Calculator (Parallel):**  
  - [Notebook example](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangGraph/workflows/parallel/no_llm.ipynb): Calculates strike rate, boundary percent, and more using parallel graph nodes.

---

## Tutorials & Examples

- **Text Splitters:**  
  [`LangChain/RAG/text_splitters/code-based.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/RAG/text_splitters/code-based.py)  
  Learn how to split code into chunks for processing.

- **Runnable Lambda Example:**  
  [`LangChain/Runnables/usecase/lambda.py`](https://github.com/harsh-mahobia/psychic-couscous/blob/main/LangChain/Runnables/usecase/lambda.py)  
  A simple example of a lambda runnable for word counting.

---

## Resources

- Learn more about [LangChain](https://python.langchain.com/)
- Explore [LangGraph](https://github.com/langchain-ai/langgraph)
- [HuggingFace Transformers](https://huggingface.co/docs/transformers/index)

---

## Contributing

This repository is a tutorial resource—feel free to fork, experiment, and submit issues or suggestions for improvement!

---

## License

MIT License

---

**Happy Learning! Dive into the code, experiment, and build your own agents 🚀**
