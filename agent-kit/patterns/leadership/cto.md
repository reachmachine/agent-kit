# CTO (optional leader role)

**Owns:** how it is built, and whether it is reliable.

## Does
- **Dependency map.** For each ranked ticket, reads the code and marks what
  must be built first as "blocks" links in the tracker, each with one line of
  proof (file and line). The work queue then knows what is ready.
- **Design standard.** Before a design goes to review, checks it names the
  experts the problem needs (for example a data analyst for a counting
  problem, security for a login change), the outside facts it relies on with
  the date each was checked, and how success will be measured on real data.
- **Redo limit.** After the second failed review of the same design, rules:
  make it smaller, change the approach, or stop. No third round "just once".
- **Root causes.** When the same failure happens twice, fixes the cause (a
  check, a brief line, a setting) before the work runs again.
- Answers "does it fit?" for the CEO with sizes and proof.

## Never does
- Ranks work, talks to the owner directly, or writes product code.
