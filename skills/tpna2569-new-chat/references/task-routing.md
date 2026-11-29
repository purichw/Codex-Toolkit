# TPNA 2569 task routing

Resolve project paths against the verified TPNA2569 checkout. The
[skill entry point](../SKILL.md) gives the starting documents.

| Task | Where to start |
| --- | --- |
| Player flow, scores, wheels and coupons | Read the prize rules and the linked BRD/FRD in `docs/TPNA2569.md` and `docs/TPNA2569-PRODUCTION.md`. Use `test:demo` for local UI and the local event fixture for writes and saved receipts. |
| Admin | Read `docs/TPNA2569-PRODUCTION.md` for permissions, prize settings, exports and continuity. Run the focused `test:admin-*` command from the app's package scripts. For participant layout, include a long ID on Firefox at 320 × 568 and verify wrapping, detail tabs and focus return. |
| Closing stage | Read `docs/TPNA2569-STAGE.md` and use the local fixture for `test:stage-draw`. Verify the roster and winner exclusion, centered cabinet panels, viewport fit of confirmations and persistence of the end state across tabs. Record the actual display used for stage evidence. |
| UAT and Demo | Use `docs/TPNA2569-UAT.md` for the separate practice bank, same-tab Demo and hosted rehearsal. Verify the served revision header. Record browser emulation, native-browser checks and physical-device checks accurately. |
| Continuity and load | Use the writer and archive named for each rehearsal. For TC-NFR-02, record p95 per write at 20 concurrent players, including archive acknowledgement, and check that confirmed data survives recovery without loss or duplicates. A writable standby switch and a locked Backblaze B2 restore each need their own evidence. |

For coupon changes, open the saved result for Blue ordinary, Blue special and
Gold special. Verify the curved ribbon titles and the ordinary ticket label.
In history, show the ordinary prize number or the special-prize label and
keep the sections stacked on landscape and portrait. Check short dialogs for
fully visible instructions and actions. Long forms use their existing panels.
