# Boundaries and Input Confirmation

## Purpose

When the user's intent is unclear or key boundaries are missing, converge on the task with **a few questions**. When information is incomplete you may skip asking, infer from the available material, and **state the assumptions**.

## Opening

```
To support the patent review / conversion / disclosure drafting, let me confirm a few boundaries first; you may skip any of them and I will infer from the material you have already given.
```

## Question sequence

### Q1: task type

```
What would you like me to do?
A. Assess whether an idea/scheme is suitable for filing an invention patent
B. Convert a paper or technical description into a patent disclosure
C. Modify/supplement an existing disclosure
D. Novelty search and prior-art comparison
E. Output Word/A4 or the full application
(multiple choices allowed, or describe it in your own words)
```

### Q2: technical topic

```
Please describe the technical topic in one sentence, e.g. "multimodal retrieval ranking" or "industrial defect grading detection".
```

### Q3: input material

```
Please provide: the path to the paper / technical description / disclosure, or paste the text; a bare idea description also works.
```

### Q4: template

```
Do you have an institutional disclosure template or a reference format? Provide it if so; if not, do you agree to use the built-in generic template?
```

### Q5: patent type preference

```
Claim preference: method / system / apparatus / undecided
```

## Summary

Restate the confirmed items as 3–6 bullet lines, then route to the corresponding `prompts/*.md` mode.
