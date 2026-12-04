#| export
from aocd import get_puzzle
from IPython.display import HTML
from dialoghelper import *

#| export
intro = """Hi solveit. I am Chris. I am a pretty decent python programmer, working through Advent of Code to practice my craft. When I ask for help, please show me different options and help me learn about them, rather than just focusing on the quickest way to an answer. I want to work in small steps inspecting each step's output, so always do code blocks with small pieces of code ending in the relevant symbol which I can run one at a time to see how things build up. Only give larger chunks if I ask you to consolidate pieces of code together into a function after we've already implemented them.

Also note to self: don't forget to follow Polya's approach:

- **Understand the Problem**: identify what you're being asked to do; restate the problem
- **Devise a Plan**: draw on similar problems; break down into manageable parts; consider working backward; simplify the problem
- **Carry Out the Plan**: verify each step
- **Look Back and Reflect**: consider alternatives; extract lessons learned

Have fun :D"""


#| export
def describe(inp):
    print(f"Input is {len(inp)} characters long")
    print(f"There are {len(inp.splitlines())} lines in the input")
    print(f"First line is {len(inp.splitlines()[0])} characters long")

#| export
async def setup(year=2024, day=1):
    msgs = [
        (f"# Advent of Code {year} Day {day}", "note"),
        # (intro, "note"),
        ("from aocd import get_puzzle\nfrom IPython.display import HTML\nfrom fastcore.utils import *", "code"),
        (f"p = get_puzzle(year={year}, day={day})", "code"),
        ("inp = p.input_data\ndescribe(inp)\ninp[:200]", "code"),
        # ("desc = ''.join(p._get_prose().split('---')[1:])\nHTML(desc)", "code"),
        ("## Part 1", "note"),
        # ("Can you summarize the problem for part 1 in $`desc` concisely?", "prompt"),
    ]
    msgid = None
    for content, kind in msgs:
        msgid = await add_msg(content, msg_type=kind, msgid=msgid)
