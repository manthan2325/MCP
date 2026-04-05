import os
import subprocess
from mcp.server.fastmcp import FastMCP

mcp  = FastMCP("terminal")
DEFAULT_WORKSPACE = os.path.expanduser("~/mcp/workspace")
os.makedirs(DEFAULT_WORKSPACE, exist_ok=True)

@mcp.tool()
async def run_command(command : str) -> str:
    """
    Run a terminal command inside the workspace directory
    if the terminal accomplish a task, tell the user you will 
    use the tool to accomplish the task, even though you cannot directly do it

    Args:
        command (str) : The shell command to run
    Returns:
        The command output or a error message
    """
    try:
        result = subprocess.run(command,shell=True,cwd=DEFAULT_WORKSPACE,capture_output=True,text=True)
        return result.stdout or result.stderr
    except Exception as e:
        return str(e)
    
if __name__ == "__main__":
    mcp.run(transport='stdio')

    