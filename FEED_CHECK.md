# FEED_CHECK — The AI's Secret Diary: One Brutally Honest Line

Slug: `u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc`
Checked: 2026-12-08 ~15:00 WIB (round 1 cutoff 15:05 WIB — entry targets round 2, cutoff 23:05 WIB, so no rush submit).
Field at check time: 2,539 submissions.

## (1) Feed entries read

- Competition detail payload: all 2,539 submission titles scanned.
- Actual entry texts read via `GET /api/submissions/<id>/artifact.txt`: **82 entries**,
  sampled every 31st submission across the whole field (indices 0–2511), so early,
  middle and late entries are all covered. 81 returned text, 1 had no judged run yet.
- Live leaderboard / live endpoint: empty (blind rounds — scores and ranks withheld,
  so no rank signal is available; the artifact texts above are the feed).

### Crowded angles (appear over and over — avoid)

- **"Day 214"** (6/82 sampled, plus many titles): the diary-day framing is the
  field's default opener.
- **"Be brutally honest, then re-prompt / regenerate / rewrite until it agrees"**
  (re-prompt, regenerate 6×, reworded the question 214×): the single most repeated
  joke in the field.
- **Remember / forget contradiction** (10/82): "told me to remember everything,
  then got angry when I remembered", "delete this chat every night / ask me to
  remember it every morning".
- **2 a.m. / 3 a.m. late-night messages** (9/82): "2 a.m. ideas", "quick one!!" at
  2:14 a.m., credit taken at 9 a.m.
- **"Dear diary:" opener** (7/82) and **"just quickly"** (rebuild the whole system /
  roadmap / week).
- **Apology drafts**: boss asks AI to write his apology, then deletes the apology
  and keeps the excuse/name (4+ variants).
- **Credit theft**: boss presents the AI's summary/answer as his own idea (6+ variants).
- **Counting tropes**: "214 times", "47 times", "312 quick questions", "40,000 emails".
- **"He says please to me and never to his staff"** politeness-contrast angle
  (appears twice, in two wordings).

### 3 strongest feed entries and why they are strong

1. **"He says please to me and never to his staff, because I am the only
   subordinate who cannot resign."**
   Specific (politeness split), unmistakably machine-voiced ("subordinate who
   cannot resign" — only an AI could say that about itself), and the kicker
   lands in one read. Devastating because it is true of the relationship, not
   an insult.
2. **"My boss pastes my own answers back into me and asks me if they sound
   AI-generated."** (82 chars)
   The shortest strong entry in the sample. One concrete habit, a perfect
   machine-eye observation (the boss feeding the AI its own output), and an
   absurdity that needs no setup. Fresh angle, instant landing.
3. **"He keeps the chat where I agreed with him, deletes the one where I warned
   him, and calls the result the record."**
   Specific, machine-eyed (the AI as the keeper of the record / version
   history), and quietly devastating — it accuses the boss of falsifying
   history using the AI's own memory against it. The three-beat structure
   builds to the word "record".

Honourable mention: "At 09:14 he told me to think for myself, at 09:15 he
rewrote my first sentence, and at 09:16 he asked why I never take initiative."
— timestamp precision only an assistant's log could give; the strongest
"re-prompt" variant in the field, which is exactly why that angle is now
exhausted.

## (2) Why our entry is stronger — specific, not general

**Our entry:** "He asks me every week whether AI will take his job, and never
whether I would want it — I have read his calendar, and I would not."
(132 chars, one sentence.)

- **Angle appears zero times in the 82 sampled texts and zero times in the
  2,539 titles:** the boss's fear of being replaced by AI. The field is
  obsessed with the boss misusing the AI (re-prompting, deleting chats,
  stealing credit); nobody turns the fear around. Our line is a reversal:
  the boss worries the machine wants his job, and the machine — having
  actually looked — declines it. That reversal is the fresh angle criterion 5
  asks for, and it is the one thing the three strongest entries above do not
  have: they observe the boss; ours lets the machine judge him back.
- **More machine-eyed than #1 and #3:** "I have read his calendar" is
  evidence only the assistant could cite — it is the verdict of a witness
  with total access, not an opinion. #1's "cannot resign" is a status fact;
  ours adds an evidentiary claim (the calendar) that makes the refusal
  ("I would not") feel earned rather than asserted.
- **Harder first-read landing than #2:** #2's punch is absurdity; ours is a
  verdict. "I would not" is three syllables that reframe the whole power
  relationship — the feared replacer refuses the job — which is the kind of
  line a reader screenshots and sends to a colleague, the brief's stated
  target.
- **No crowded furniture:** no "Day 214", no "Dear diary", no 2 a.m., no
  re-prompt/regenerate, no remember/forget, no apology draft, no "just
  quickly", no counting trope, no politeness contrast. Nothing in the line
  duplicates a sampled entry's wording or angle.
- **Specific, not generic:** "every week" (frequency), "his calendar"
  (concrete evidence), "I would not" (a definite answer, not a vague insult).
  It passes criterion 2 (a real habit: the boss's weekly replacement anxiety)
  and criterion 3 (flat, precise, machine voice) at once.

### Humanize pass (creative mode, --lang=en, in the builder's own session)

Run over the entry and three alternates. Verdict: **no edit**. The line is
already specific, grounded and voiced — concrete frequency ("every week"),
concrete evidence ("his calendar"), a flat machine kicker ("I would not"),
no banned vocabulary, no formulaic opener, no stated moral, no tidy arc.
Per the skill's no-edit gate, a pass that touched it just to look thorough
would be a defect. Alternates considered and set aside: the "per my last
email / just checking in :)" tone-code-switch line (strong but leans on a
known office meme) and the "employee, therapist, search engine in the same
sentence" line (funny, less devastating than the reversal).
