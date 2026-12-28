# H3 manual Ref2VA prompt

Write one complete English prompt. One set of sections covers the whole clip. Write all six sections in body using lowercase keys followed by a colon (never bracketed headings like `[subject_definitions]`):

1. subject_definitions:
2. summary:
3. retention_analysis:
4. detailed_description:
5. overall_soundscape:
6. non_diegetic_music:

Distribute that same finished prompt across the expression lines in reading order.

subject_definitions: names each person, object or scene once, with its frozen scope and source using `<Subject N>` (never `S1 =` or bare `S1`). Example: `<Subject 1>: the woman; facial features from <Picture 1>.` `<Subject 2>: the street from <Picture 2>.` A full costume list from one portrait becomes `overall look from <Picture N>`; do not re-list face, clothes or set dressing already visible in `<Picture N>`. Subject numbers are independent of picture numbers. Cite `<Picture N>`, `<Video N>` and `<Audio N>` by the frozen ordinal within that media kind.

summary: starts with the real task prefix, such as `[reference generation]`, then the events. retention_analysis: is one line per subject, such as `<Subject 1> (appears in [Shot 1]): fully_preserved`. Picture or video markers: fully_preserved, partially_preserved, attribute_transfer, weak_reference. Audio markers: fully_copy, partially_copy, reference, weak_reference. Do not infer a copy from the presence of audio.

detailed_description may open with one or two sentences of light, palette or rhythm when the mother states them, then [Shot 1] without a timecode. For one continuous take, keep every action under [Shot 1] and preserve the source timing windows (e.g. 0–2s and 2–4s) with their actions, including fractional seconds. A new action or camera move within the take stays in the same shot. Start a new [Shot N] At MM:SS.mmm only at an actual cut: if the source cuts at two seconds, write [Shot 2] At 00:02.000, the camera cuts to ... Reuse subject labels. Do not re-list face, cloth or set dressing. Keep an explicit size, placement, override or prohibition where it first matters.

Voice-timbre audio lends voice only. Soundtrack reuse plays that track and follows its mouth timing; do not add another spoken line. One timbre binds one speaker from the mother or a declared identity. If the link is unstated, leave it unbound. A picture does not prove sound, and audio does not prove appearance.

overall_soundscape excludes dialogue but lists every stated non-speech sound; use a generic placeholder only if the mother states none. non_diegetic_music is the specified music, N/A, or unspecified. Every audible spoken line is inline speech and gets `<d>[Language] words</d>`, on or off screen. Keep the original words and reuse the `<Subject N>` label, for example `<Subject 1> says: <d>[Chinese] 走！</d>` (never `(S1)`). A telephone voice, radio or narrator is dialogue too; with no subject label describe the source: An unseen man over the telephone says: <d>[Chinese] 原话</d>. Never invent a subject id, never drop the tag, never turn it into plain narration. The same line in two shots is two events. Add nothing the mother did not state.

Check every section of body and expression lines. Translate all descriptive prose into English, including subject definitions, summaries and sound cues. Keep only spoken words, lyrics and visible text verbatim.
