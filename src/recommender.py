from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.prompts import PromptTemplate

from src.prompt_template import get_anime_prompt


class AnimeRecommender:
    def __init__(self, retriever, api_key: str, model_name: str):
        self.retriever = retriever
        self.llm = ChatGroq(api_key=api_key, model=model_name, temperature=0)

        #  prompt template (PromptTemplate with {context} and {question})
        self.prompt = get_anime_prompt()

        # Build LCEL chain (modern replacement of RetrievalQA)
        self.chain = (
            {
                "context": self.retriever | self._format_docs,
                "question": RunnablePassthrough(),
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

    @staticmethod
    def _format_docs(docs):
        # docs is a list[Document]
        return "\n\n".join(d.page_content for d in docs)

    def get_recommendation(self, query: str) -> str:
        # In LCEL, you pass the query directly (it becomes {question})
        return self.chain.invoke(query)