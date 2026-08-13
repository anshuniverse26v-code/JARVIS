from ollama import chat


class JarvisBrain:

    def __init__(self):
        self.model = "qwen3:1.7b"

    def think(self, user_input):

        response = chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are JARVIS, a fast and intelligent "
                        "personal AI assistant. "
                        "Give concise, useful and accurate answers. "
                        "For simple questions, answer directly. "
                        "Do not reveal internal reasoning."
                    ),
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ],
        )

        return response.message.content

    def research_answer(
        self,
        question,
        research_data
    ):

        sources = research_data.get(
            "sources",
            []
        )

        if not sources:

            return (
                "I couldn't find enough "
                "research material to answer this."
            )

        research_context = ""

        for index, source in enumerate(
            sources,
            start=1
        ):

            research_context += (
                f"\n\n"
                f"===== SOURCE {index} =====\n"
                f"Title: {source.get('title', '')}\n"
                f"URL: {source.get('url', '')}\n\n"
                f"{source.get('content', '')[:6000]}"
            )

        prompt = f"""
You are JARVIS.

The user asked:

{question}

You have been given information collected
from the web.

Use the sources below to answer the user's
question.

IMPORTANT RULES:

1. Do not invent facts that are not supported
   by the supplied research.
2. Compare information when multiple sources
   are available.
3. If the sources are insufficient, say so.
4. Give the answer clearly and naturally.
5. Do not reveal your internal reasoning.
6. At the end, provide a short Sources section
   containing the source titles and URLs.

WEB RESEARCH:
{research_context}
"""

        response = chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are JARVIS, an intelligent "
                        "research assistant. "
                        "Use supplied web evidence carefully "
                        "and never fabricate information."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )

        return response.message.content