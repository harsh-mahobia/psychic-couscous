
#splitting the text by sematic meaning
#in other world splitting the text based on means

sample = """
Farmers were working hard in the fields, preparing the soil and planting seeds for the next season. The sun was bright, and the air smelled of earth and fresh grass. The Indian Premier League (IPL) is the biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.


Terrorism is a big danger to peace and safety. It causes harm to people and creates fear in cities and villages. When such attacks happen, they leave behind pain and sadness. To fight terrorism, we need strong laws, alert security forces, and support from people who care about peace and safety.
"""


#another approach
#1. splitting text into sentence
#2. Use Any Embedding model for each sentence
#3. Use cosine similarity and use sliding window to merge lowest cosine similarity value with a chunk

#the langchain approach

from langchain_experimental.text_splitters import SemanticChunker


splitter = SemanticChunker(
    #any embedding model,
    breakpoint_threshold_type = "standard_deviation",
    breakpoint_threshold_amount = 1
)

#breakpoint_threshold_type - SD, Gradients