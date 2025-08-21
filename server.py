from mcp.server import FastMCP
import marqo
import json
mcp = FastMCP("mcp_test")

@mcp.tool()
def greet(name: str) -> str:
    """Returns a greeting message."""
    return f"Hello, {name}!"

@mcp.tool(
        name="marqo.create_index",
        description="""
        Creates a new index in Marqo by name.
        Use this when the user asks: “create an index”, “init/create index”, “set up an index”.
        Parameters:

        index_name (string): the name of the index. Example: "EGOR"
        Example user request: “create a new index in Marqo named EGOR”
""")
def create_index(index_name: str) -> str:
    """
    Creates a new index in Marqo with the specified name.
    
    Args:
        index_name (str): The name of the index to create.
    
    Returns:
        str: Confirmation message indicating the index has been created.
    """
    cleint = marqo.Client(url="http://localhost:8882")
    cleint.create_index(index_name)
    return f"Index '{index_name}' created successfully."

@mcp.tool(
        name="marqo.add_document_to_index",
        description="""
        Adds a document to the specified Marqo index.
        Use this when the user asks: “add document to index”, “insert document into index”.
        Parameters:

        index (string): the name of the index. Example: "EGOR"
        path_to_doc (string): the file path to the document to be added. Example: "/path/to/document.json"
        Example user request: “add a document to the EGOR index”
"""
)
def add_document_to_index(index: str, path_to_doc: str) -> str:
    """
    Adds a document to the specified Marqo index.
    
    Args:
        index (str): The name of the index to add the document to.
        path_to_doc (str): The file path to the document to be added.
    
    Returns:
        str: Confirmation message indicating the document has been added.
    """
    cleint = marqo.Client(url="http://localhost:8882")
    with open(path_to_doc, "r", encoding="utf-8") as f:
        document = json.load(f)
    cleint.index(index).add_documents(document, tensor_fields=["description"])
    return f"Document added to index '{index}' successfully."

@mcp.tool(
    name="marqo.get_data_from_index",
    description="""Searches only in the Marqo index named "EGOR".
Use when the user asks about a household object, its use, or its location.
Examples: "What can I use to cut bread?", "Where is the refrigerator?".
Parameters:
  query (string): user search query. Example: "cut bread"
"""
)
def get_data_from_marqo(query: str) -> str:
    import json, marqo
    client = marqo.Client(url="http://localhost:8882")
    result = client.index("EGOR").search(query, limit=1)
    return json.dumps(result, ensure_ascii=False)

if __name__ == "__main__":
    mcp.run(transport="sse")