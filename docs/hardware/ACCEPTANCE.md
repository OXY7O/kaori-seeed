# Seeed reTerminal Sticky — hardware acceptance and recovery gate

Status: BLOCKED until physical device is available. This is a checklist, not a validated flashing instruction.

## A. Factory baseline

- [ ] Identify hardware revision, stock firmware version and official documentation revision.
- [ ] Inspect physical condition, charging, battery gauge and USB enumeration.
- [ ] Verify display, touch, buttons, RTC, IMU, temperature/humidity, microphone, buzzer, Wi-Fi/BLE and MicroSD where supported.
- [ ] Document observed flash capacity, partition layout and boot/recovery capabilities using read-only inspection.

## B. Recovery readiness

- [ ] Confirm documented recovery method for the exact board revision.
- [ ] Back up stock firmware where supported; calculate SHA-256 and keep two private copies.
- [ ] Verify recovery artifacts and instructions, and demonstrate restoration under an approved, controlled test.
- [ ] Record known limitations such as read protection or unavailable factory images. Stop if recoverability is uncertain.
- [ ] Do not change irreversible eFuse/security configuration in engineering tests.

## C. Custom firmware acceptance (after B)

- [ ] Boot minimal firmware; verify serial diagnostics without secrets.
- [ ] Exercise display refresh/ghosting, touch coordinates, all required input and sensor functions.
- [ ] Verify storage persistence, network failure, low battery and restart behavior.
- [ ] Measure deep sleep and active current; verify wake sources and refresh latency.
- [ ] Validate update rollback and recovery before release qualification.

## Evidence record

Use a private record for serial numbers, raw dumps, device logs and network details. Public reports use synthetic/redacted data only. Capture exact commit, board revision, test conditions, result, sanitized evidence and reviewer decision. Do not mark PASS without actual execution.
