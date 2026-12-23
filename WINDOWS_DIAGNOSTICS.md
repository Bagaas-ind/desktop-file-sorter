# Windows Diagnostics

Use these checks when Desktop File Sorter does not start or cannot access a selected folder.

## Application does not start

1. Open PowerShell in the extracted project directory.
2. Confirm that Python is available:

```powershell
python --version
python -m tkinter
```

3. Start the app from the terminal so that startup errors remain visible:

```powershell
python main.py
```

If the Tkinter test cannot open its sample window, check the Python installation and its optional Tcl/Tk components.

## Folder cannot be scanned

- Confirm that the selected folder still exists.
- Check that the current Windows account can list the folder's contents.
- Close applications that may be holding files with restrictive locks.
- Try a small test folder containing copies of non-sensitive files.
- Remember that the documented scan scope is the selected folder's direct files, not nested folders.

## A file cannot be moved

A move may fail if the source or destination becomes unavailable, the file is locked, or the account lacks permission. Close the application using the file and retry only after checking the preview again.

## Collecting a useful bug report

Include the Windows version, Python version, application revision, exact error text, and a minimal reproduction using sample files. Do not attach private documents or disclose personal folder paths unless necessary; redact usernames and sensitive directory names.

Do not run the application as Administrator as a default workaround. First identify the specific permission or path issue.
