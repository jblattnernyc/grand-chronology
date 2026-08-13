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
        if not (exists process "Microsoft Excel") then error "Excel accessibility process unavailable" number -27601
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

on assertAddinsInactive(outputLines)
    tell application "Microsoft Excel"
        repeat with i from 1 to count of add ins
            set ai to add in i
            set aiName to (get name of ai)
            set aiInstalled to ((get installed of ai) is true)
            set end of outputLines to "ADDIN=" & aiName & "|" & aiInstalled
            if aiInstalled then error "Installed or active add-in: " & aiName number -27602
        end repeat
    end tell
    return outputLines
end assertAddinsInactive

on run argv
    if (count of argv) is not 2 then error "Expected exact no-op path and worksheet name" number -27603
    set workbookPath to item 1 of argv
    set expectedSheetName to item 2 of argv
    set outputLines to {}
    set ownedWorkbook to missing value
    set openedOwnedWorkbook to false
    set activePhase to "INITIALIZATION"
    try
        set activePhase to "EXCEL_ENVIRONMENT_GATE"
        tell application "Microsoft Excel"
            launch
            delay 1
            if (count of workbooks) is not 0 then error "A workbook was already open; user-owned workbook protection gate" number -27604
            set end of outputLines to "EXCEL_VERSION=" & version
            set end of outputLines to "EXCEL_BUILD=" & build
            set outputLines to my assertAddinsInactive(outputLines)
        end tell
        set activePhase to "PRE_OPEN_TASK_PANE_GATE"
        if my countVisibleWebAreas() is not 0 then error "Visible task pane before no-op open" number -27605
        set end of outputLines to "PRE_OPEN_WEB_AREAS=0"

        set activePhase to "OPEN_EXACT_NO_OP_CONTROL"
        tell application "Microsoft Excel"
            set ownedWorkbook to open workbook workbook file name workbookPath read only false
            set openedOwnedWorkbook to true
            delay 1
            if (count of workbooks) is not 1 then error "Controller did not isolate exactly one workbook" number -27606
            if (get full name of ownedWorkbook) is not workbookPath then error "Opened workbook path mismatch" number -27607
            if (count of worksheets of ownedWorkbook) is not 1 then error "Worksheet count mismatch" number -27608
            set targetSheet to worksheet 1 of ownedWorkbook
            if (get name of targetSheet) is not expectedSheetName then error "Worksheet name mismatch" number -27609
            set end of outputLines to "OPENED_PATH=" & (get full name of ownedWorkbook)
            set end of outputLines to "WORKSHEET_NAME=" & (get name of targetSheet)
        end tell
        set activePhase to "POST_OPEN_TASK_PANE_GATE"
        if my countVisibleWebAreas() is not 0 then error "Visible task pane after no-op open" number -27610
        set end of outputLines to "POST_OPEN_WEB_AREAS=0"

        tell application "Microsoft Excel"
            set activePhase to "EXACTLY_ONE_SAVE"
            save ownedWorkbook
            set end of outputLines to "SAVE_COUNT=1"
            set end of outputLines to "SAVED_AFTER_SAVE=" & (get saved of ownedWorkbook)
            set activePhase to "CLOSE_WITHOUT_SECOND_SAVE"
            close ownedWorkbook saving no
            set openedOwnedWorkbook to false
            set end of outputLines to "CLOSED_WITHOUT_SECOND_SAVE=true"
            if (count of workbooks) is not 0 then error "Workbook remained open after exact-path close" number -27611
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
        error "GC_BATCH_NOOP|" & errorNumber & "|PHASE=" & activePhase & "|" & errorMessage number errorNumber
    end try
end run
