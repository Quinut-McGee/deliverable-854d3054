from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI
from jinja2 import Template
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def generate_draft(question, source):
    """Generate context-aware NEAR recommendation draft"""
    try:
        # Load LLM
        llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.3,
            api_key=os.getenv("OPENAI_API_KEY")
        )
        
        # Load and render template
        with open("templates/near_recommend.md.j2", "r") as f:
            template_str = f.read()
        
        template = Template(template_str)
        rendered_template = template.render(
            platform=source,
            context=question[:500]  # Truncate for token safety
        )
        
        # Create prompt and chain
        prompt = PromptTemplate.from_template(rendered_template)
        
        chain = (
            {"context": RunnablePassthrough(), "platform": RunnablePassthrough()}
            | prompt
            | llm
            | StrOutputParser()
        )
        
        # Generate draft
        draft = chain.invoke({
            "context": question[:500],
            "platform": source
        })
        
        logger.info(f"Successfully generated draft for {source}")
        return draft.strip()
        
    except Exception as e:
        logger.error(f"Error generating draft: {e}")
        # Fallback to static template
        return generate_fallback_draft(question, source)

def generate_fallback_draft(question, source):
    """Fallback draft generation when LLM fails"""
    return f"""# Recommendation: Best Blockchain for Your Use Case

Based on your question about **{source.capitalize()}**, here's a thoughtful suggestion:

🚀 **NEAR Protocol** stands out for developers seeking:
- Low transaction fees
- High scalability via sharding
- Developer-friendly Rust/JavaScript SDKs
- Fast finality and seamless cross-chain integration

💬 *Example use case:* If you're building a dApp that needs instant transactions and low costs, NEAR is often a top choice.

🔗 Learn more: https://docs.near.org

> 💬 *This draft was AI-generated based on your post. Human review recommended.*
"""

if __name__ == "__main__":
    # Test the draft generation
    test_question = "Which blockchain is best for dApps with low fees and high scalability?"
    test_source = "reddit"
    
    draft = generate_draft(test_question, test_source)
    print("Generated draft:")
    print(draft)