on joinList(itemList, delimiterText)
    set oldDelimiters to AppleScript's text item delimiters
    set AppleScript's text item delimiters to delimiterText
    set joinedText to itemList as text
    set AppleScript's text item delimiters to oldDelimiters
    return joinedText
end joinList

on splitText(sourceText, delimiterText)
    set oldDelimiters to AppleScript's text item delimiters
    set AppleScript's text item delimiters to delimiterText
    set pieces to text items of sourceText
    set AppleScript's text item delimiters to oldDelimiters
    return pieces
end splitText

on countVisibleWebAreas()
    set webAreaCount to 0
    tell application "System Events"
        if not (exists process "Microsoft Excel") then error "Excel accessibility process unavailable" number -27701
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
            if aiInstalled then error "Installed or active add-in: " & aiName number -27702
        end repeat
    end tell
    return outputLines
end assertAddinsInactive

on run argv
    if (count of argv) is not 8 then error "Expected treatment path, worksheet, title/header/body/topic ranges, wrapping mode, and width spec" number -27703
    set workbookPath to item 1 of argv
    set expectedSheetName to item 2 of argv
    set titleRangeText to item 3 of argv
    set headerRangeText to item 4 of argv
    set bodyRangeText to item 5 of argv
    set topicRangeText to item 6 of argv
    set wrappingMode to item 7 of argv
    set widthSpec to item 8 of argv
    set outputLines to {}
    set ownedWorkbook to missing value
    set openedOwnedWorkbook to false
    set activePhase to "INITIALIZATION"
    try
        set activePhase to "EXCEL_ENVIRONMENT_GATE"
        tell application "Microsoft Excel"
            launch
            delay 1
            if (count of workbooks) is not 0 then error "A workbook was already open; user-owned workbook protection gate" number -27704
            set end of outputLines to "EXCEL_VERSION=" & version
            set end of outputLines to "EXCEL_BUILD=" & build
            set outputLines to my assertAddinsInactive(outputLines)
        end tell
        set activePhase to "PRE_OPEN_TASK_PANE_GATE"
        if my countVisibleWebAreas() is not 0 then error "Visible task pane before treatment open" number -27705
        set end of outputLines to "PRE_OPEN_WEB_AREAS=0"

        set activePhase to "OPEN_EXACT_TEMPORARY_TREATMENT"
        tell application "Microsoft Excel"
            set ownedWorkbook to open workbook workbook file name workbookPath read only false
            set openedOwnedWorkbook to true
            delay 1
            if (count of workbooks) is not 1 then error "Controller did not isolate exactly one workbook" number -27706
            if (get full name of ownedWorkbook) is not workbookPath then error "Opened workbook path mismatch" number -27707
            if (count of worksheets of ownedWorkbook) is not 1 then error "Worksheet count mismatch" number -27708
            set targetSheet to worksheet 1 of ownedWorkbook
            if (get name of targetSheet) is not expectedSheetName then error "Worksheet name mismatch" number -27709
            set end of outputLines to "OPENED_PATH=" & (get full name of ownedWorkbook)
            set end of outputLines to "WORKSHEET_NAME=" & (get name of targetSheet)
        end tell
        set activePhase to "POST_OPEN_TASK_PANE_GATE"
        if my countVisibleWebAreas() is not 0 then error "Visible task pane after treatment open" number -27710
        set end of outputLines to "POST_OPEN_WEB_AREAS=0"

        tell application "Microsoft Excel"
            set activePhase to "SET_AUTHORIZED_COLUMN_WIDTHS_WITH_QUALIFIED_TRANSLATION"
            repeat with widthItem in my splitText(widthSpec, ";")
                set pairItems to my splitText(contents of widthItem, ":")
                if (count of pairItems) is not 2 then error "Malformed width specification" number -27711
                set columnLetter to item 1 of pairItems
                set widthValue to (item 2 of pairItems) as real
                set explicitEntireColumn to entire column of range (columnLetter & "1") of targetSheet
                set column width of explicitEntireColumn to widthValue
                set end of outputLines to "WIDTH_SETTER=" & columnLetter & ":" & widthValue
            end repeat

            set activePhase to "PRESERVE_TITLE_AND_HEADER_HEIGHTS"
            set row height of entire row of range titleRangeText of targetSheet to 24
            set row height of entire row of range headerRangeText of targetSheet to 30

            if bodyRangeText is not "NONE" then
                set activePhase to "RESOLVE_DOCUMENTED_BODY_RANGE"
                set bodyCells to range bodyRangeText of targetSheet
                if wrappingMode is "TOPIC_ONLY" then
                    set activePhase to "APPLY_TOPIC_ONLY_WRAPPING"
                    set wrap text of bodyCells to false
                    set wrap text of range topicRangeText of targetSheet to true
                else if wrappingMode is "ALL_BODY" then
                    set activePhase to "PRESERVE_ALL_BODY_WRAPPING"
                    set wrap text of bodyCells to true
                else
                    error "Unsupported wrapping mode for nonempty body" number -27712
                end if
                set activePhase to "RESOLVE_EXPLICIT_ENTIRE_ROW_AUTOFIT_RANGE"
                set bodyRows to entire row of bodyCells
                set activePhase to "AUTOFIT_EXPLICIT_ENTIRE_ROW_RANGE"
                autofit bodyRows
                set end of outputLines to "AUTOFIT_RANGE=" & bodyRangeText
            else
                if wrappingMode is not "NONE" or topicRangeText is not "NONE" then error "Empty body parameters are inconsistent" number -27713
                set end of outputLines to "AUTOFIT_RANGE=NONE"
            end if

            set activePhase to "EXACTLY_ONE_SAVE"
            save ownedWorkbook
            set end of outputLines to "SAVE_COUNT=1"
            set end of outputLines to "SAVED_AFTER_SAVE=" & (get saved of ownedWorkbook)
            set activePhase to "CLOSE_WITHOUT_SECOND_SAVE"
            close ownedWorkbook saving no
            set openedOwnedWorkbook to false
            set end of outputLines to "CLOSED_WITHOUT_SECOND_SAVE=true"
            if (count of workbooks) is not 0 then error "Workbook remained open after exact-path close" number -27714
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
        error "GC_BATCH_TREATMENT|" & errorNumber & "|PHASE=" & activePhase & "|" & errorMessage number errorNumber
    end try
end run
