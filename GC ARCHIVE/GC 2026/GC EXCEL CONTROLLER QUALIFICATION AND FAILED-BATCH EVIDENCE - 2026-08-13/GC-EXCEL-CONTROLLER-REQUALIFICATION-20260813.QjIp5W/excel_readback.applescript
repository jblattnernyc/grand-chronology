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
        if not (exists process "Microsoft Excel") then error "Excel accessibility process unavailable" number -27301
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

on run argv
    if (count of argv) is not 2 then error "Expected treatment path and screenshot path" number -27302
    set workbookPath to item 1 of argv
    set screenshotPath to item 2 of argv
    set outputLines to {}
    set ownedWorkbook to missing value
    set openedOwnedWorkbook to false
    set activePhase to "INITIALIZATION"
    try
        set activePhase to "EXCEL_ENVIRONMENT_GATE"
        tell application "Microsoft Excel"
            launch
            delay 1
            if (count of workbooks) is not 0 then error "A workbook was already open" number -27303
            repeat with i from 1 to count of add ins
                set ai to add in i
                set aiName to (get name of ai)
                set aiInstalled to ((get installed of ai) is true)
                set end of outputLines to "ADDIN=" & aiName & "|" & aiInstalled
                if aiInstalled then error "Installed or active add-in: " & aiName number -27304
            end repeat
        end tell
        if my countVisibleWebAreas() is not 0 then error "Visible task pane before readback" number -27305

        set activePhase to "OPEN_EXACT_TREATMENT_FOR_NO_SAVE_READBACK"
        tell application "Microsoft Excel"
            set ownedWorkbook to open workbook workbook file name workbookPath read only false
            set openedOwnedWorkbook to true
            delay 1
            if (count of workbooks) is not 1 then error "Readback did not isolate exactly one workbook" number -27306
            if (get full name of ownedWorkbook) is not workbookPath then error "Readback path mismatch" number -27307
        end tell
        if my countVisibleWebAreas() is not 0 then error "Visible task pane after readback open" number -27308

        tell application "Microsoft Excel"
            set targetSheet to worksheet 1 of ownedWorkbook
            set end of outputLines to "WORKBOOK_COUNT=" & (count of workbooks)
            set end of outputLines to "WORKSHEET_COUNT=" & (count of worksheets of ownedWorkbook)
            set end of outputLines to "WORKSHEET_NAME=" & (get name of targetSheet)
            set usedAddress to get address of used range of targetSheet row absolute false column absolute false
            set end of outputLines to "USED_RANGE=" & usedAddress
            set end of outputLines to "SAVED_STATE=" & (get saved of ownedWorkbook)
            repeat with columnLetter in {"A", "B", "C", "D", "E"}
                set columnAnchor to range ((contents of columnLetter) & "1") of targetSheet
                set columnRange to entire column of columnAnchor
                set end of outputLines to "COLUMN_WIDTH_POINTS=" & (contents of columnLetter) & ":" & (get width of columnRange)
            end repeat
            set rowOneRange to entire row of range "A1" of targetSheet
            set rowTwoRange to entire row of range "A2" of targetSheet
            set end of outputLines to "ROW_1_HEIGHT=" & (get row height of rowOneRange)
            set end of outputLines to "ROW_2_HEIGHT=" & (get row height of rowTwoRange)
            repeat with rowNumber from 3 to 10
                set bodyRowAnchor to range ("A" & (rowNumber as text)) of targetSheet
                set bodyRowRange to entire row of bodyRowAnchor
                set end of outputLines to "BODY_ROW_HEIGHT=" & rowNumber & ":" & (get row height of bodyRowRange)
            end repeat
            repeat with columnLetter in {"A", "B", "C", "D", "E"}
                set bodyColumn to range ((contents of columnLetter) & "3:" & (contents of columnLetter) & "10") of targetSheet
                set end of outputLines to "BODY_COLUMN_WRAP=" & (contents of columnLetter) & ":" & (get wrap text of bodyColumn)
            end repeat
            set zoom of active window to 75
            set window state of active window to window state maximized
            activate
        end tell
        delay 2
        set activePhase to "CAPTURE_NATIVE_VISUAL_EVIDENCE"
        tell application "System Events"
            tell process "Microsoft Excel"
                set frontmost to true
                set windowPosition to position of window 1
                set windowSize to size of window 1
            end tell
        end tell
        set xValue to item 1 of windowPosition
        set yValue to item 2 of windowPosition
        set widthValue to item 1 of windowSize
        set heightValue to item 2 of windowSize
        do shell script "/usr/sbin/screencapture -x -R" & xValue & "," & yValue & "," & widthValue & "," & heightValue & " " & quoted form of screenshotPath
        set end of outputLines to "SCREENSHOT=" & screenshotPath

        tell application "Microsoft Excel"
            close ownedWorkbook saving no
            set openedOwnedWorkbook to false
            set end of outputLines to "CLOSED_WITHOUT_SAVE=true"
            if (count of workbooks) is not 0 then error "Workbook remained open after readback close" number -27309
            quit saving no
        end tell
        set end of outputLines to "TASK_PANE_STATE=NONE"
        return my joinList(outputLines, ASCII character 10)
    on error errorMessage number errorNumber
        if openedOwnedWorkbook then
            try
                tell application "Microsoft Excel" to close ownedWorkbook saving no
            end try
        end if
        try
            tell application "Microsoft Excel"
                if (count of workbooks) is 0 then quit saving no
            end tell
        end try
        error "GC_REQUAL_READBACK|" & errorNumber & "|PHASE=" & activePhase & "|" & errorMessage number errorNumber
    end try
end run
