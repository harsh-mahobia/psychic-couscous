from langchain.text_splitter import RecursiveCharacterTextSplitter, Language


code = """
def function():
    return "this is program"
"""


splitter = RecursiveCharacterTextSplitter.from_language(
    language = Language.PYTHON,
    chunk_size=20,
    chunk_overlap=0,
)

chunks = splitter.create_documents([code])
print(len(chunks))

print(chunks)