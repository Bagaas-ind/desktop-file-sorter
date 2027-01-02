# File operation safety

Desktop File Sorter moves files locally after the user reviews a scan preview and confirms the operation.

## Before organizing
1. Select the intended folder and verify its path in Settings.
2. Review the scan results and each proposed destination.
3. Close applications that may be writing to files in the selected folder.
4. Keep a separate backup of irreplaceable files. Undo history is not a backup.

## Name collisions
A destination that already contains a file with the same name must not be overwritten intentionally. The sorter should choose a distinct numbered destination name and report the resulting path in the operation history.

## Undo expectations
Undo can restore a moved file only when the recorded destination still exists and the original path is available. If the original path has been reused, or the moved file has been changed or removed, stop and report the conflict rather than replacing another file.

## Scope
The documented scan behavior is non-recursive: only files directly inside the selected folder are considered. Nested folders are not traversed. Review the preview before every batch.

## Recovery review

After a batch completes:
- Compare the completed-operation count with the previewed item count.
- Inspect skipped and failed entries instead of assuming the whole batch succeeded.
- Confirm that every undo record refers to an operation from that batch.
- Do not delete history while a recovery operation is in progress.
- Re-scan the source and destination folders before retrying a failed item.

If a file's state is ambiguous, preserve both the file and its history record for manual inspection.