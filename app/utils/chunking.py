from langchain_text_splitters import RecursiveCharacterTextSplitter

class ChunkingService:

    @staticmethod
    def split_text(text: str):

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=50,
            length_function=len
        )

        chunks = text_splitter.split_text(text)

        return chunks