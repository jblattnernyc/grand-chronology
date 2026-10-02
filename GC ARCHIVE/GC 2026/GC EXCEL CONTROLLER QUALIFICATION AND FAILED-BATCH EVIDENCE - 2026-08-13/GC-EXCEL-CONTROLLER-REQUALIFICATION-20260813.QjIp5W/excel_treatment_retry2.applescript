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
        if not (exists process "Microsoft Excel") then error "Excel accessibility process unavailable" number -27401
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
            if aiInstalled then error "Installed or active add-in: " & aiName number -27402
        end repeat
    end tell
    return outputLines
end assertAddinsInactive

on run argv
    if (count of argv) is not 1 then error "Expected exact treatment path" number -27403
    set workbookPath to item 1 of argv
    set outputLines to {}
    set ownedWorkbook to missing value
    set openedOwnedWorkbook to false
    set activePhase to "INITIALIZATION"
    try
        set activePhase to "EXCEL_ENVIRONMENT_GATE"
        tell application "Microsoft Excel"
            launch
            delay 1
            if (count of workbooks) is not 0 then error "A workbook was already open; user-owned workbook protection gate" number -27404
            set end of outputLines to "EXCEL_VERSION=" & version
            set end of outputLines to "EXCEL_BUILD=" & build
            set outputLines to my assertAddinsInactive(outputLines)
        end tell
        set activePhase to "PRE_OPEN_TASK_PANE_GATE"
        set preAreas to my countVisibleWebAreas()
        if preAreas is not 0 then error "Visible task pane before treatment open" number -27405
        set end of outputLines to "PRE_OPEN_WEB_AREAS=0"

        set activePhase to "OPEN_EXACT_TEMPORARY_TREATMENT"
        tell application "Microsoft Excel"
            set ownedWorkbook to open workbook workbook file name workbookPath read only false
            set openedOwnedWorkbook to true
            delay 1
            if (count of workbooks) is not 1 then error "Controller did not isolate exactly one workbook" number -27406
            if (get full name of ownedWorkbook) is not workbookPath then error "Opened workbook path mismatch" number -27407
            set end of outputLines to "OPENED_PATH=" & (get full name of ownedWorkbook)
        end tell
        set activePhase to "POST_OPEN_TASK_PANE_GATE"
        set postAreas to my countVisibleWebAreas()
        if postAreas is not 0 then error "Visible task pane after treatment open" number -27408
        set end of outputLines to "POST_OPEN_WEB_AREAS=0"

        tell application "Microsoft Excel"
            set activePhase to "RESOLVE_TARGET_WORKSHEET"
            set targetSheet to worksheet 1 of ownedWorkbook

            set activePhase to "SET_AUTHORIZED_COLUMN_WIDTHS_WITH_OBSERVED_NATIVE_TRANSLATION"
            set widthPairs to {{"A", 29.1640625}, {"B", 10.83203125}, {"C", 27.5}, {"D", 29.1640625}, {"E", 42.5}}
            repeat with pairItem in widthPairs
                set columnLetter to item 1 of pairItem
                set widthValue to item 2 of pairItem
                set anchorCell to range (columnLetter & "1") of targetSheet
                set explicitEntireColumn to entire column of anchorCell
                set column width of explicitEntireColumn to widthValue
            end repeat

            set activePhase to "PRESERVE_TITLE_AND_HEADER_HEIGHTS"
            set titleCells to range "A1:E1" of targetSheet
            set titleRows to entire row of titleCells
            set row height of titleRows to 24
            set headerCells to range "A2:E2" of targetSheet
            set headerRows to entire row of headerCells
            set row height of headerRows to 30

            set activePhase to "APPLY_AUTHORIZED_WRAPPING"
            set bodyCells to range "A3:E10" of targetSheet
            set wrap text of bodyCells to false
            set topicCells to range "A3:A10" of targetSheet
            set wrap text of topicCells to true

            set activePhase to "RESOLVE_EXPLICIT_ENTIRE_ROW_AUTOFIT_RANGE"
            set bodyRows to entire row of bodyCells
            set activePhase to "AUTOFIT_EXPLICIT_ENTIRE_ROW_RANGE"
            autofit bodyRows

            set activePhase to "EXACTLY_ONE_SAVE"
            save ownedWorkbook
            set end of outputLines to "SAVE_COUNT=1"
            set end of outputLines to "SAVED_AFTER_SAVE=" & (get saved of ownedWorkbook)

            set activePhase to "CLOSE_WITHOUT_SECOND_SAVE"
            close ownedWorkbook saving no
            set openedOwnedWorkbook to false
            set end of outputLines to "CLOSED_WITHOUT_SECOND_SAVE=true"
            if (count of workbooks) is not 0 then error "Workbook remained open after exact-path close" number -27409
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
        error "GC_REQUAL_RETRY2|" & errorNumber & "|PHASE=" & activePhase & "|" & errorMessage number errorNumber
    end try
end run
