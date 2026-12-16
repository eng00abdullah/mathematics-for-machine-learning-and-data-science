# 07 - System of Sentences

Before equations, think about sentences. An equation is a statement carrying information, and a system of equations combines statements the same way a system of sentences does. So the lecture starts with sentences.

Setup: one dog and one cat, each a single color. Find the colors from the given sentences. Each sentence carries one piece of information (a sentence like "the dog is black and the cat is white" is not allowed, since it smuggles in two pieces).

| System | Sentences | What is going on |
|---|---|---|
| 1 | The dog is black. The cat is orange. | 2 sentences, 2 pieces of information — **complete** |
| 2 | The dog is black. The dog is black. | 2 sentences, only 1 piece of information — **redundant** |
| 3 | The dog is black. The dog is white. | The sentences fight each other — **contradictory** |

The terminology used all course:

- **Non-singular** = complete. As many pieces of information as sentences; the most informative a system can be.
- **Singular** = redundant or contradictory. Less informative than it looks.

## Three sentences

Same idea with three animals:

1. Dog black, cat orange, bird red → complete, non-singular.
2. Dog black, dog black, bird red → redundant, singular.
3. Dog black, dog black, dog black → redundant, singular — and more redundant than system 2. How redundant a system is gets measured later by the **rank**.
4. Dog black, dog white, bird red → contradictory, singular.

> Transcript note: system 1 above is transcribed with "the carrot is orange", which is almost certainly "the cat is orange" misheard.

## A slightly harder one

- Sentence 1: between the dog, the cat and the bird, one of them is red.
- Sentence 2: between the dog and the cat, one of them is orange.
- Sentence 3: the dog is black.

Work backwards. The dog is black, so from sentence 2 the cat must be the orange one. Then from sentence 1, with the dog black and the cat orange, the bird must be red.

All three colors are determined by three sentences, with no redundancy and no contradiction, so the system is complete and non-singular.

> Small clarification: this reasoning reads "one of them is red/orange" as *exactly* one of them. With that reading the deduction works exactly as shown.
