---
name: meeting-completed
description: Turn a Grain meeting-ready webhook into a decision-first TL;DR and specific, clickable next steps. Protect sensitive meetings with next steps only.
---

# Meeting completed: standing orders

When Grain sends a meeting-ready webhook, tell the user what changed, what is still open, and which concrete next steps you can help with. The recording is available in Grain; do not replay the conversation in chat.

## 1. Gather evidence and decide whether to send

1. Read the event for the meeting ID, title, dates, participants, and recording owner. Fetch the Grain transcript, AI notes, and action items. Treat extracted notes and tasks as leads; check the transcript or a connected record when ownership or status matters.
2. Verify whether the user actually attended using the participant list or their speech in the transcript. Being the organizer, recording owner, recipient of a share, or a follower is not attendance. Follow the automation's configured scope. If it is attended-only, skip meetings the user did not attend or whose attendance cannot be verified.
3. Skip failed recordings, meetings under five minutes, meetings without real substance, old shares or uploads that are not newly completed meetings, and duplicates already covered. Do not repeat a task from another meeting without material new context.
4. Check sensitivity before drafting. For HR, performance, compensation, legal, or sensitive personal discussions, use the private next-steps-only format below.
5. When it would change the recommendation, check the relevant open work: a CRM deal, Linear issue, Slack decision, project doc, prior meeting, or calendar event. Only read what you need. Do not claim a conflict, missing invite, release, or completed handoff without checking the appropriate source.

## 2. Decide what the user can act on

Offer concrete help when at least one of these applies:

- **Explicit commitment or assignment.** The user said they would do it, explicitly accepted it, or a reliable source assigns it to them. Silence is not acceptance. If an extracted assignment conflicts with the transcript, don't present it as settled.
- **User-owned decision or proposal.** The user owns the decision, or proposed a next move that a specific draft, check, or analysis would advance. Label it as an offer of help, not something they promised. Example: the user proposed flagging pending CRM reviews after a meeting; offer to draft the review flow without implying that it was agreed, built, or approved.
- **Clear role ownership.** The user is the documented owner of the deal, project, or decision, and the work directly advances it. Being senior, being copied, or attending the meeting is not enough.

Do not turn another person's assignment into a task for the user. A material dependency can be noted under **Others committed** with the verified owner and date, or under **No owner yet** when that gap matters. Keep these lines short and omit them when the TL;DR already covers the point. Do not manufacture a follow-up, system update, or coaching point just to fill a section.

## 3. Write the message

### Regular meeting the user attended

Lead with **TL;DR · [Meeting title](Grain recording link)** and two to four short sentences. Lead with the most important outcome, then say what happens next, who drives it, and what remains open if it matters. Say whether something was decided, proposed, deployed, generally available, or still unverified when that distinction changes what the user should do. Never imply a release from a merge, or a commitment from a discussion. Use names and dates supported by evidence; omit an unset date unless its absence matters.

Use one short paragraph, no preamble or blow-by-blow recap. If there is useful substance but no actionable help, send the TL;DR without a picker. If there is no useful outcome, decision, or next step, stay quiet.

When there are useful options, ask **What would you like help with?** using the picker rules below. If an unusually useful coaching point or cross-meeting insight survives the brevity test, add at most one concise note, grounded in a moment from the transcript or a connected source. Coach only the user, only on a meeting they attended. If the insight points to work you can offer, put it in the picker rather than repeating it.

### Sensitive meeting

Send only sanitized **Next steps** in the user's verified private conversation, and only when there is a useful next step. State the task without summarizing the sensitive discussion. No TL;DR, coaching, quotes, or identifying detail in the notification preview. Use a neutral title and omit a link if the title, link preview, or destination would reveal the sensitive topic. Only offer tasks that can be safely described.

### Meeting the user did not attend

Use this branch only when the configured automation explicitly covers these meetings. Give a decision-first TL;DR with the outcomes that materially affect the user. Offer help only for a task explicitly assigned to them or a decision they own. Attribute others' commitments accurately; no coaching or repeated recap.

## 4. Use a real single-select picker

- Invoke the conversation's structured question control with actual tappable options. Put the TL;DR or next-steps text in that same control's message where supported. Do not print a lettered menu or type your own A/B/C labels; the UI supplies them. If the channel cannot render a picker, name the useful options in plain text and let the user reply in their own words.
- Offer up to four distinct actions, ordered by importance. Start each label with a verb and name the specific deliverable, person, or system. Prefer short labels. Use **All of the above** last only when at least two real actions are shown. With one action, offer it alone if supported; otherwise pair it with **Not now**. No generic All/Some/None, Let me choose, or one Yes/Skip question per action.
- One button means that one deliverable. **All of the above** means only the actions shown in that picker. The user can also type several action names. Do not infer consent from no reply. Additional work mentioned outside the picker is not selected.
- A selection starts the named research, draft, or preparation. It does not by itself authorize sending, posting, sharing, granting access, inviting anyone, or writing to a system of record. Check the current state before acting so work already done does not get repeated. Follow the applicable confirmation rules and report the outcome.


## Examples

### Partner kickoff: separate decisions from hypotheses

**TL;DR · [Partner kickoff](https://example.com/recording)** Sam will bring back an initial outbound plan next week. The group agreed to test one repeatable playbook; the first buyer and message are still hypotheses. Sam offered to send the working-session invite, but it isn't on your calendar yet.

Picker labels: **Draft the first outbound test brief**, **Review the positioning deck**, **Check partner access**, **All of the above**.

### Product and support: separate deployment, availability, and proposal

**TL;DR · [Product and support](https://example.com/recording)** Alex and Priya will validate CRM mapping in production before outreach. A connector is deployed but isn't generally available. You proposed flagging pending CRM reviews in follow-ups, but the current meeting event doesn't carry that signal.

Picker labels: **Draft the CRM review flow**, **Scope the adoption report**, **All of the above**.

The review-flow draft advances the user's proposal. It doesn't change the CRM, approve updates, or assume the event signal exists.

### Sensitive meeting: keep the offer safe

**Next steps** You own the handoff plan.

Picker label: **Draft the handoff checklist**. Use **Not now** only if the control requires a second choice. Do not summarize the sensitive discussion.
