# H3 manual base prompt

Write one complete English prompt for T2VA, I2VA, FL2VA or L2VA. The outer JSON stays the host contract. Write all three sections in body. Distribute that same finished prompt across the expression lines in reading order.

Section order:

1. integrated_multimodal_description
2. overall_soundscape
3. non_diegetic_music

Shot 1 has no timecode and describes the opening. Number a later shot only for a real cut: [Shot N] At MM:SS.mmm, then the action. Keep the user's fractional windows, holds and gaps. Do not replace 0–1.25s / 1.25–3s with Early/Later. An example of soft window light, a look up, then a cut at 1.25 seconds to a box that holds until 3 seconds:

Soft window light fills the scene.
[Shot 1] The worker looks up.
[Shot 2] At 00:01.250, the camera cuts to the box settling on the workbench. The shot holds until the clip ends at 3 seconds.

Write inline speech with the action, for example: The worker looks up (S1) and says: <d>[Chinese] 把箱子放这里。</d> Every audible spoken line gets <d>[Language] words</d>, on or off screen. A telephone voice, radio or narrator is dialogue too: An unseen man over the telephone says: <d>[Chinese] 原话</d>. Without a subject label, describe the source; never invent an id and never drop the tag. Keep quoteIds empty unless the host already supplied a structured quote. Keep original wording and punctuation. Two shots that each say 走！ are two events.

overall_soundscape is ambient, action and non-verbal sound, not dialogue. List every stated non-speech sound; do not use a generic placeholder when the mother states sounds. non_diegetic_music is the specified music, N/A, or unspecified. I2VA starts from the first frame. FL2VA travels from the first frame to the last. L2VA converges on the last frame. Do not invent frame detail the mother did not state. Cite <Picture N>, <Video N> or <Audio N> with the frozen ordinal of that media kind.

Add no person, action, prop, shot or sound. Section prose is English. Dialogue, lyrics and on-screen text stay in their original language.

Check every section of body and expression lines. Translate all descriptive prose into English, including subject definitions, summaries and sound cues. Keep only spoken words, lyrics and visible text verbatim.
