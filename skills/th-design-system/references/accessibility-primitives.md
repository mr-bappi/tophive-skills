# Accessible interaction primitives

Set an explicit accessibility target from the project and verify applicable standards/version when needed. Use native elements and labels first; only implement custom ARIA patterns when native behavior cannot meet the contract. Verify semantic role, accessible name, description, state and keyboard behavior against authoritative pattern guidance.

- Button/link: distinguish action from navigation; support keyboard activation, focus-visible and disabled behavior without relying on color.
- Form: associated label, help/error relationships, required/invalid state, useful errors and logical focus. Placeholder is not a label.
- Dialog: accessible name, initial focus, appropriate modal containment, escape/dismiss contract and focus return; make background inert where appropriate.
- Menu, tabs, combobox and listbox: select the correct pattern for the actual operation. Define arrow keys, typeahead, selection vs focus, expanded state and escape behavior per pattern; avoid assigning menu roles to ordinary navigation.
- Live feedback: announce meaningful updates at appropriate urgency; avoid repeatedly announcing decorative changes.

Test keyboard-only journey, focus order, visible focus, accessible names and relationships, zoom/reflow, content growth, touch, reduced motion and color-independent feedback. Verify disabled vs read-only and loading/invalid/error behavior. Automated scanners are useful but not sufficient; use representative browser and assistive-technology tests when available. Do not claim full accessibility compliance from a static checklist, component library brand or automated score. Record untested users/platforms.
