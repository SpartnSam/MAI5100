# HW1 Written Answers

**Name: Steve Samuels**

**Student ID: 1036804**

---

## Autograder output

Paste the "Provisional grades" block from `python autograder.py --no-graphics`:

```
Provisional grades
==================
Question q1: 0/4
Question q2: 0/5
Question q3: 0/5
Question q4: 0/5
Question q5: 0/6
Question q6: 0/6
Question q7: 0/5
Question q8: 0/4
Question q9: 0/8
------------------
Total: 0/48
```

---

## Part C: UG Exam Timetabling

### C2.1 Results table

| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |
|---|---|---|---:|---:|---:|---:|
| ug_tiny | plain backtracking | Yes | 8 | 109 | 0.1 | 9 |
| ug_tiny | MRV | Yes | 8 | 120 | 0.1 | 5 |
| ug_tiny | MRV + LCV | Yes | 8 | 7032 | 0.6 | 5 |
| ug_tiny | MRV + forward checking | Yes | 8 | 374 | 0.1 | 6 |
| ug_tiny | MRV + MAC | Yes | 8 | 1929 | 0.6 | 6 |
| ug_tiny | min-conflicts | Yes | 11 | 620 | 0.1 | 5 |
| ug_small | plain backtracking | Gave up | 50001 | 12194741 | 1864.0 | - |
| ug_small | MRV | Gave up | 50001 | 14431820 | 2305.3 | - |
| ug_small | MRV + LCV | Gave up | 50001 | 361941525 | 31634.6 | - |
| ug_small | MRV + forward checking | Yes | 64 | 5422 | 1.1 | 38 |
| ug_small | MRV + MAC | Yes | 22 | 59049 | 14.4 | 38 |
| ug_small | min-conflicts | Yes | 98 | 85160 | 11.3 | 36 |
| ug_medium | plain backtracking | Gave up | 50001 | 15671282 | 2585.0 | - |
| ug_medium | MRV | Gave up | 50001 | 27130363 | 4015.4 | - |
| ug_medium | MRV + LCV | Yes | 551 | 4242253 | 384.2 | 53 |
| ug_medium | MRV + forward checking | Yes | 203 | 17118 | 3.4 | 66 |
| ug_medium | MRV + MAC | Yes | 33 | 225431 | 52.3 | 66 |
| ug_medium | min-conflicts | Yes | 79 | 116980 | 14.3 | 62 |

### C2.2 Analysis

### C2.3 Formulation critique

### Bonus: improveTimetable (optional)

Method, and back-to-back count before and after on `ug_medium`:

---

## Part D: Written Problems

### D1. Arc consistency by hand

1. Constraint graph:
2. AC-3 trace (queue and domain reductions, in order):
3. What AC-3 alone tells you:
4. Why two colours are impossible:

### D2. Backtracking with forward checking (R&N 6.8, adapted)

| Step | Assignment | Domains after forward checking | Backtrack? |
|---|---|---|---|
| 1 | A1 = | | |

Final colouring:

### D3. Local search

1.
2.

### D4. Game trees

1. Root value, action, and leaves not evaluated:
2. Expectimax root value and action; why Pacman might prefer expectimax:
3. Non-zero-sum games:

---

## Generative AI Log

| Tool | What I asked | How I used the answer |
|---|---|---|
| | | |
