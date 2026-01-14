from mcp.server.fastmcp import FastMCP
from search_utils import search_docs
import logging

# Initialize FastMCP server
mcp = FastMCP("SUMO Documentation Server")

@mcp.tool()
def search_sumo_documentation(query: str) -> str:
    """
    Searches the local SUMO (Simulation of Urban MObility) documentation for a given topic or query.
    Use this to find details about SUMO modules, commands, parameters, or tutorials.
    
    Args:
        query: The search term or question (e.g., "traci", "car following model", "netedit").
    
    Returns:
        A string containing relevant sections from the documentation.
    """
    results = search_docs(query)
    return "\n\n".join(results)

if __name__ == "__main__":
    # The server will run on stdio by default which is what we want for local usage
    mcp.run()

