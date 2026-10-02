set outputLines to {}
tell application "Microsoft Excel"
    launch
    set workbookCount to count of workbooks
    set end of outputLines to "WORKBOOK_COUNT=" & workbookCount
    set addinCount to count of add ins
    repeat with i from 1 to addinCount
        set ai to add in i
        set aiInstalled to (get installed of ai)
        set aiName to (get name of ai)
        set end of outputLines to "ADDIN=" & aiName & "|" & aiInstalled
    end repeat
    quit saving no
end tell
set AppleScript's text item delimiters to (ASCII character 10)
return outputLines as text
