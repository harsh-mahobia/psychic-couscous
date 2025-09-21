#problem - 
#1. take so much time for loading N number of pdfs
#2. these directly put into memory(ram) - that cost heavy

# SOLUTION - lazy_load()

"""
1. load() 
    - eager loading, 
    - load everything at once
    - return list of Document
2. lazy_load() 
    - loads document on demand
    - A generator of Document object
    - used in stream processing(chunking, embedding)

"""


from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load()

#one by one loads the docs into memory and then removes the docs when work is done
 

for document in docs:
    print(document.metadata)