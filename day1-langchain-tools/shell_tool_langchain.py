from langchain_community.tools import ShellTool


shell_tool = ShellTool()

results = shell_tool.invoke("ls")
print(results)


# import subprocess
# from langchain_core.tools import tool


# @tool
# def run_shell_command(command: str) -> str:
#     """Execute a bash command and return its output."""
#     result = subprocess.run(
#         command,
#         shell=True,
#         capture_output=True,
#         text=True,
#     )
#     return result.stdout or result.stderr


# print(run_shell_command.invoke('echo "Hello, I\'m from shell tool"'))
