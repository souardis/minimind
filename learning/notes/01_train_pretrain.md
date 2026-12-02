# Notes: trainer/train_pretrain.py

Read the file top to bottom, then fill each section in your own words.
Line numbers refer to the file as of this commit.

## 1. What goes in and what comes out (lines 24-26, 74-100)
- Input:
- Output:

## 2. One training step (lines 26-47)
Write the steps in order. Hint: batch -> learning rate -> forward -> loss -> backward -> ??? -> step
1.
2.
3.

## 3. Why `accumulation_steps` exists (lines 36, 40)
My explanation:

## 4. Learning rate schedule (`get_lr`, line 29)
What it does, and why it changes over time:

## 5. Gradient clipping (line 42)
What problem does it prevent?

## 6. What is saved, and why two kinds of checkpoint? (lines 59-69)
- `out/pretrain_*.pth`:
- `checkpoints/..._resume.pth`:

## 7. Things I did not understand
-
