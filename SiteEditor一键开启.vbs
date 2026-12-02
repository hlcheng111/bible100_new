' Site Editor · 一鍵開啟（僅呼叫 run_site_editor.bat；僅本機維護）
Set sh = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
dir = fso.GetParentFolderName(WScript.ScriptFullName)
sh.CurrentDirectory = dir
sh.Run """" & dir & "\run_site_editor.bat""", 1, False
