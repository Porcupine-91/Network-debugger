set wshshell = wscript.CreateObject("wscript.shell")
For i = 0 To 50
    WshShell.SendKeys Chr(175)
next
wshshell.run "chrome.exe https://tinyurl.com/mtxpmhxm"