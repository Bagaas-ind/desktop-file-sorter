# Safe file organization checklist

Desktop File Sorter moves files between folders. Review the preview before confirming an organization operation.

## Before organizing

1. Select the intended source folder and verify its full path.
2. Scan the folder and review the number of files found.
3. Inspect destination groups and any collision or unsupported-file warnings.
4. Close applications that may be actively writing to files in the selected folder.
5. Back up important files before a large reorganization.

## During organization

- Do not run multiple organization operations against the same source folder at once.
- Avoid changing or deleting source and destination folders while a move is in progress.
- If an operation reports partial failure, stop and inspect the affected paths before retrying.
- Never assume a failed operation moved nothing; verify the filesystem state.

## After organization

- Compare the result with the preview.
- Open a sample of moved files to verify they remain readable.
- Keep the operation history until you are confident the result is correct.
- Use Undo only for the matching operation and review its preview or confirmation details.

The application should never promise that every move is reversible: external edits, deleted destinations, permission changes, and filesystem errors can affect recovery.