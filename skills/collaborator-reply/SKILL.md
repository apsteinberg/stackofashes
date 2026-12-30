---
name: collaborator-reply
description: Draft a Slack message or email that answers a collaborator, PI or reviewer, with each claim checked against the lab notebook and figures. Use when the user says "my collaborator is asking this", "my boss sent me this", "got this email", "another reviewer comment", "I want to update my boss", "what do you think of this slack message", or "how's this?" about a draft.
license: MIT
---

# Collaborator reply

Draft the message and stop. The user sends it.

## 1. Find the question

Restate each question in one line and number them. If the message has several, answer all of them or say which one you are leaving open. Check whether the premise is right. When it is not, correct it politely in the first sentence of that answer.

## 2. Find the evidence

- Read the `lab_notebook.md` of the analysis concerned before you answer from memory.
- For each number, find the table or notebook output it comes from. Recompute it if the data version or a filter has changed since.
- Record the source of every claim: analysis ID, figure or table, data version, and n.
- If nothing supports an answer, say that and propose the smallest analysis that would. Do not run a large one without asking.

## 3. Draft

1. The answer, in the first sentence.
2. The evidence, with the number, its denominator and the figure: "40% (8 of 20) of samples pass the filter, see the attached plot."
3. What is not known, or what could change the answer. One or two sentences.
4. What happens next, who does it, and what you need from the reader.

- Slack: short, one topic per paragraph, no headings. Email: short, with a subject line that states the result.
- Reviewer response: quote the comment, answer it, then give the exact text changed in the manuscript and where it is.
- Define each abbreviation and internal label the reader may not know. Replace analysis IDs with a plain description unless the reader uses them.
- Call preliminary results preliminary. Do not turn a correlation into a mechanism.
- Write in the user's voice. When they give you a draft, keep their wording and humor, fix what is wrong or unclear, and list what you changed.

Then apply the `unslop` rules to the draft.

## 4. Check before you show it

- Each number matches its source, and percentages match their counts.
- Attachments and links open, and the reader has access to them. A cluster path is no use to someone without an account.
- No patient identifiers. No passwords, which go in a separate message.
- Nothing about another group's unpublished work, unless the user confirms it can be shared.

## Output

1. The draft in a code block, ready to paste.
2. A short source list for the user only: claim, file, figure.
3. Any claim you could not verify, and any file the user has to attach.
