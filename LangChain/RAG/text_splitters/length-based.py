from langchain.text_splitter import CharacterTextSplitter



text = "some text"


splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0, #the value should be 10% to 20% of the chunk size value
    separator ='',
)




result = splitter.split_text(text)

print(result) # list of text


