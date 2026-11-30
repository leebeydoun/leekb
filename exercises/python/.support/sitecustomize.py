"""Makes typed answers show in the output, as they do in a terminal.

The checker sends answers to `input()` without a keyboard, so the terminal would not show them.
When PYTHON_EXERCISES_ECHO is set, this prints each answer after its question, so the output reads
the same as a run where someone typed the answers.
"""

import builtins
import os

if os.environ.get("PYTHON_EXERCISES_ECHO"):
    _input = builtins.input

    def _echoing_input(prompt=""):
        answer = _input(prompt)
        print(answer)
        return answer

    builtins.input = _echoing_input
