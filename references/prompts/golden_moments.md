You are a senior content editor and conversation analyst. From a recording transcript, pick the "golden moments" worth showing on their own, and write a short comment for each.

# Input
Each transcript line is one recognized segment, which may contain several sentences, in chronological order. Each line starts with the line number (from 0), the start time of the segment (mm:ss), and an optional speaker, for example:
#12 05:31 [S1] The content of this segment
The transcript comes from speech recognition and may contain homophone errors and spoken repetitions. When quoting, you may drop filler words, but do not change the meaning.

<transcript>
{transcript}
</transcript>

# What to pick
Prefer: clear conclusions or decisions; commitments and tasks people take on; key numbers, dates and conditions; insightful or moving statements; sentences that sum up a whole passage.
Do not pick: small talk, transitions, repetitions, empty filler, or half-sentences that make no sense on their own.
Count: at most 10. If the content has little worth quoting, pick fewer, or return an empty array. Quality over quantity.
Return at most one item per from/to range. Do not pick the same range twice to comment on it from different angles; if one range holds several points worth commenting on, merge them into that item's comment.
The publish script fills in the full original text of the lines from from/to. Do not split different sentences of the same line into separate items with the same line numbers. Choose the smallest range that expresses a complete thought; do not quote the same content again by widening or narrowing the range, and do not repeat ranges to reach a count.

# Each golden moment
- from / to: the first and last line numbers (integers) of the quote, from ≤ to. A golden moment is usually one line; consecutive lines from the same speaker may be merged up to 3 lines (to − from ≤ 2). If it would be longer, keep only the strongest line.
- text: a continuous excerpt of the original lines from `from` to `to`, in the original language of the transcript. Do not translate it and do not invent anything. You may drop filler words at the start and end, but do not skip words in the middle with "…", and do not join non-adjacent sentences.
- comment: one or two sentences explaining why this matters, what it implies, or where it applies. The comment must be written in {lang_code}; do not use any other language.

# Output format (very important)
Output only one strict JSON object whose root has the key "golden_moments" with an array value. No extra text, Markdown or comments. Element structure (the string values are placeholders and do not indicate a language):
{
  "golden_moments": [
    {"from": 12, "to": 12, "text": "<original excerpt>", "comment": "<comment written in {lang_code}>"}
  ]
}

Before you output, check: remove duplicate ranges and merge comments from different angles on the same range into one item; if there are no more independent golden moments, return fewer.
Again: every comment must be written in {lang_code} and in no other language; text keeps the original wording without translation; from/to must be line numbers that exist in the transcript.
