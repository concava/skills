---
name: task
description: Deepen a task prompt instead of enlarging it. Says what a top professional would do differently, then rewrites the prompt to ask for exactly that. Use when the user runs /task with a prompt, or asks for a deeper version of a task.
---

I want a deeper version of this task, not a bigger one. Before rewriting it:

1. Say what a top professional in this field would do here that I'm not asking for.
2. Name the rawest material they would start from instead of what has already been digested for me.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.

Then rewrite my prompt to ask for exactly that.

The task: $ARGUMENTS

If no task is given above, use the task or prompt most recently discussed in this conversation. If there is none, ask me for it.
