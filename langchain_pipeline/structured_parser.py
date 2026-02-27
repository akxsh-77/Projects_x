from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field

# We use Pydantic to define exactly how the AI should format its response.
# This directly translates to how FastAPI handles data in Week 4!
class ProductSEOData(BaseModel):
    seo_title: str = Field(description="A catchy SEO optimized title")
    short_description: str = Field(description="A 2-sentence marketing description")
    tags: list[str] = Field(description="List of 3 search tags")

def generate_langchain_pipeline():
    """Builds a structured LangChain prompt pipeline."""
    
    # 1. Create the instructions for how the output should look based on our Pydantic model
    format_instructions = "Please format your output strictly as a JSON object with the following keys: seo_title, short_description, tags."
    
    # 2. Build the Prompt Template
    template = """
    You are an expert e-commerce copywriter.
    Given the product name and technical specs, generate marketing copy.
    
    Product: {product_name}
    Specs: {specs}
    
    {format_instructions}
    """
    
    prompt = PromptTemplate(
        input_variables=["product_name", "specs"],
        partial_variables={"format_instructions": format_instructions},
        template=template
    )
    
    # 3. Simulate formatting the prompt (what would be sent to ChatOpenAI)
    formatted_prompt = prompt.format(
        product_name="Mechanical Keyboard", 
        specs="Blue switches, RGB lighting, 104 keys"
    )
    
    print("--- LangChain Structured Output Pipeline ---")
    print("\n[Compiled Prompt Ready for LLM Execution]:\n")
    print(formatted_prompt)
    print("\n[Architecture Goal]: By using Pydantic here, we ensure the AI's output can be directly fed into our FastAPI backend.")

if __name__ == "__main__":
    generate_langchain_pipeline()