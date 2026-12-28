# H3 dedicated shot and sound lines

The h3@1 compiler emits field labels, cite tokens, alignment headers and structured quotes. Write the action, camera and sound that belong in those fields. Do not emit the labels yourself on this path.

## Shots

Keep the mother shot order. Do not add a cut for phases inside one shot. Shot 1 has no timecode. Each later real cut starts as [Shot N] At MM:SS.mmm. Keep fractional seconds, holds, gaps and approximate wording with the action they belong to. Do not scale times to the generation duration. A difference from that duration is a non-blocking note, not a reason to drop the fact.

Describe a camera move only when the mother has one: type, direction, speed, amplitude and any lock. Keep each subject's identity, position, action and relationships. Do not add people, props, hits or shots to make an action feel stronger.

## Voices and sound

Every audible spoken, sung or read-out line is inline: speaker says: <d>[Language] exact words</d>, on or off screen. A telephone voice, radio or narrator is dialogue too. With no subject label, describe the source (an unseen man over the telephone says: <d>[Chinese] words</d>); never invent an id or drop the tag. <d> is inline text, not a field label. Ordinary drafts keep the words inline and leave quoteIds empty. When the compiler already holds a quoteId, do not write that occurrence again. The same sentence in two shots is two events. Do not dedupe or rewrite it.

overall_soundscape holds ambient sound, physical action sound and non-verbal human sound. It does not repeat dialogue, lyrics or audience-only music. non_diegetic_music holds music the characters cannot hear: the specified music, N/A when the mother says there is none, or unspecified when music is not mentioned. Put diegetic sound on the event that produces it. List every stated non-speech sound; use a placeholder only when none is stated.

## Frames

I2VA: the first picture anchors the opening. FL2VA: the first and last pictures anchor one continuous path. L2VA: the picture anchors the ending, and earlier events converge on it. T2VA has no picture header. Do not invent appearance from a frame that the mother did not state. A picture constrains only its frozen role.

## Checks

Every mother fact appears once in a compatible field. Add no time or reference. Keep dialogue, voiceover, lyrics and visible text verbatim. Preserve negation in English. Before returning, translate any remaining Chinese prose in every section into English.
