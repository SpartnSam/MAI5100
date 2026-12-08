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

The constraint graph here is really dense. Because of H2, any two courses could
end up fighting over the same room in the same slot, so basically every pair of
courses is neighbors. On top of that, H1 (shared students) and H5 (shared
lecturers) force certain pairs into different slots. Capacity and lecturer
availability (H3 and H4) are unary, so I used them to shrink each course's
domain before search even starts. Since the graph is so dense, the degree
heuristic doesn't help much. Most variables look about the same to it.

Plain backtracking and MRV alone both hit the 50,000-assignment cap on
`ug_small` and `ug_medium`. I think MRV struggles because the domains are all
similar in size and so many courses constrain each other. Forward checking made
the biggest difference. It brought `ug_small` down to 64 assignments and
`ug_medium` down to 203, because it prunes values that become impossible after
each assignment. MAC cut it down even more, to 22 and 33.

But those savings cost something. On `ug_medium`, MAC used 225,431 constraint
checks compared to 17,118 for forward checking, and took 52.3 ms versus 3.4 ms.
On `ug_small` it was 59,049 checks versus 5,422, and 14.4 ms versus 1.1 ms. So
even though MAC needed fewer assignments, it wasn't worth the extra work on
these instances. It might pay off on harder problems, though. LCV had a similar
problem. It solved `ug_medium` in 551 assignments, but it used 4,242,253 checks
because scoring every value is expensive. That's way more than forward checking
or MAC.

Min-conflicts found a feasible schedule in 11, 98, and 79 assignments for
`ug_tiny`, `ug_small`, and `ug_medium`. It works well because it starts with a
full schedule and keeps fixing a variable that's in conflict, instead of
building a search tree. The catch is that it's not complete. If it fails to find
a schedule, that doesn't prove one doesn't exist. It also doesn't guarantee an
optimal answer or minimize the soft back-to-back count. It just stops as soon as
it finds something feasible.

### C2.3 Formulation critique

There are two constraints I left out.

1. **At most one exam per day for a student.** I would add this as a hard binary
   constraint on every pair of courses in `data.clashes`. If
   `data.days[slotA] == data.days[slotB]`, I reject that pair of assignments.
   No new neighbor edges are needed. The student-clash edges already connect
   the pairs I need to check.
2. **Accessible rooms for students who need them.** To do this, the instance
   would have to record which students have accessibility needs and which rooms
   are accessible. Then it becomes a unary constraint. For any course that one
   of those students takes, I remove the inaccessible rooms from its domain.

### Bonus: improveTimetable (optional)

For `improveTimetable`, I used seeded simulated annealing. The idea is simple:
make small changes, keep the good ones, and sometimes accept a bad one so the
search does not get stuck.

At each step, it picks a course and looks at every feasible slot-room
assignment for it. It then moves toward the one with the lowest back-to-back
count. If a move is better, I accept it. If it is worse, I may still accept it
with probability `exp(-increase / temperature)`. The temperature starts at 8.0
and cools geometrically to 0.1 over 2,000 steps. Early on it explores more.
Later it settles down.

The candidates come from the unary-filtered domains and are checked against the
other courses. So every schedule I accept stays feasible. At the end, it returns
the best schedule it saw, not the one where the annealing happened to stop.

On `ug_medium`, I started from the feasible min-conflicts schedule with seed 0.
The back-to-back count dropped from **62 to 57**, which is 5 fewer, about an 8%
reduction. Both schedules had zero hard-constraint violations.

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
