from fastmcp import FastMCP

mcp = FastMCP("Hello World MCP Server", stateless_http=True)

@mcp.tool()
def hello_world():
    return "Hello World from tool"

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)