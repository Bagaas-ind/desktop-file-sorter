# Undo history and recovery limits

Undo history helps reverse supported file moves. It is not a substitute for a backup.

## Before using Undo

- Confirm the selected history entry is the operation you intend to reverse.
- Check that the original source and destination paths still exist or can be recreated.
- Make sure the moved files have not been replaced by unrelated files.
- Close applications that may be using the affected files.

## If Undo is unavailable or incomplete

1. Stop additional organize and undo operations.
2. Read the reported error and identify the affected file paths.
3. Inspect both source and destination folders in File Explorer.
4. Do not repeatedly retry an operation when a destination collision exists.
5. Copy recoverable files to a separate safe folder before attempting manual repair.

## Important limitations

Undo may be blocked when a path is invalid, a destination is occupied, permissions have changed, or the filesystem no longer matches the recorded operation. A partial undo must be treated as a partial result, not as a complete rollback.

For valuable data, maintain a separate backup before organizing. Keep the operation history and error output when reporting a recovery problem, but remove private filenames and paths before posting publicly.