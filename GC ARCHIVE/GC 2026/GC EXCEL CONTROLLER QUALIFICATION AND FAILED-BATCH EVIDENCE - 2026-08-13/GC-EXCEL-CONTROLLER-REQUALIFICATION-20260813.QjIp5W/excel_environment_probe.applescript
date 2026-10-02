on joinList(itemList, delimiterText)
    set oldDelimiters to AppleScript's text item delimiters
    set AppleScript's text item delimiters to delimiterText
    set joinedText to itemList as text
    set AppleScript's text item delimiters to oldDelimiters
    return joinedText
end joinList

on countVisibleWebAreas()
    set webAreaCount to 0
    tell application "System Events"
        if not (exists process "Microsoft Excel") then error "Excel accessibility process unavailable" number -27101
        tell process "Microsoft Excel"
            repeat with w in windows
                repeat with uiRef in entire contents of w
                    try
                        set uiItem to contents of uiRef
                        if (value of attribute "AXRole" of uiItem) is "AXWebArea" then set webAreaCount to webAreaCount + 1
                    end try
                end repeat
            end repeat
        end tell
    end tell
    return webAreaCount
end countVisibleWebAreas

on run
    set outputLines to {}
    tell application "Microsoft Excel"
        launch
        delay 1
        if (count of workbooks) is not 0 then error "A workbook was already open" number -27102
        set end of outputLines to "WORKBOOK_COUNT=0"
        set end of outputLines to "EXCEL_VERSION=" & version
        set end of outputLines to "EXCEL_BUILD=" & build
        repeat with i from 1 to count of add ins
            set ai to add in i
            set aiName to (get name of ai)
            set aiInstalled to ((get installed of ai) is true)
            set end of outputLines to "ADDIN=" & aiName & "|" & aiInstalled
            if aiInstalled then error "Installed or active add-in: " & aiName number -27103
        end repeat
    end tell
    set webAreas to my countVisibleWebAreas()
    if webAreas is not 0 then error "Visible task-pane web area detected" number -27104
    set end of outputLines to "WEB_AREA_COUNT=0"
    tell application "Microsoft Excel" to quit saving no
    return my joinList(outputLines, ASCII character 10)
end run
