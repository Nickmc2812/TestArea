# Triage Process

## Before: inconsistent intake

- Support pastes bug details into Slack in free-form text.
- Engineers ask follow-up questions: which version? which OS? how many customers?
- The same bug is filed multiple times with different severities.

## After: standardized intake

Every signal is normalized to the same fields before an engineer sees it.

### Required fields on every issue

- Severity (P0-P3) with the reason it was assigned
- Component
- Platform and app version
- Customer tier(s) affected
- Data-loss risk
- Links to every source signal (Zendesk ticket, Slack thread)

### Weekly triage meeting

1. Review everything labeled `needs-triage`.
2. Confirm or override the computed severity. **Overrides must be commented**, so the rubric
   can be improved over time.
3. Assign an owner and remove `needs-triage`.
4. P0/P1 issues are paged to the on-call engineer immediately, outside this meeting.

### Closing the loop

When an issue is fixed, support uses the linked source signals to reply to each customer and
to acknowledge the internal Slack thread.
