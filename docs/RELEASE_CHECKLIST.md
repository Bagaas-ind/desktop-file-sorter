# Release checklist

- [ ] Run the complete unit test suite on Windows.
- [ ] Verify the app starts with the supported Python version and standard Tkinter installation.
- [ ] Test selecting a custom folder containing spaces and non-ASCII characters.
- [ ] Test a dry scan and verify that scanning alone does not move files.
- [ ] Test duplicate destination names and confirm no existing file is replaced.
- [ ] Test Undo when the original path is free.
- [ ] Test Undo conflict handling when the original path is occupied.
- [ ] Confirm history survives the expected application restart behavior.
- [ ] Build the distributable from a clean environment and launch it on a machine without the development environment.
- [ ] Update screenshots and release notes only after the tested build matches them.

Do not describe a check as passed until it has been run on the release candidate.
