# Destination Filename Collision Policy

Desktop File Sorter should protect existing destination files when organizing a batch.

## Expected behavior

When a source file's proposed destination name is already occupied, the application should choose a non-conflicting numbered filename rather than intentionally replacing the existing file.

Example:

```text
PDF/
├── invoice.pdf
└── invoice (1).pdf
```

If another file named `invoice.pdf` is organized into the same folder, it should receive the next available name according to the application's naming convention.

## Safety expectations

- Never silently overwrite an existing destination.
- Keep the original source path in the operation record.
- Report the final destination path so the user can understand what happened.
- If a move fails, report the failure and do not record it as a successful move.
- Re-check destination availability at move time; a preview can become stale if another process changes the folder.
- Do not assume that matching filenames mean matching file contents.

## User review

The preview should make proposed destination folders clear before the user confirms organization. If a collision changes the final filename, the operation summary should make that visible.

## Recovery

Undo should use the recorded original and final paths. If the original path is occupied or the moved file no longer exists at its recorded destination, the app should report that the item could not be restored automatically rather than overwriting another file.
