
"""
    NUMBER OF PDF PAGES = len(loader)
    loader = [
        Document(page_content = "", metadata={"page":0, "soorce":"file.pdf",...}),
        Document(page_content = "", metadata={"page":1, "soorce":"file.pdf",...})
    ]
"""

#underlying uses pypdf library



from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)