on joinList(itemsList, delimiterText)
    set oldDelimiters to AppleScript's text item delimiters
    set AppleScript's text item delimiters to delimiterText
    set joinedText to itemsList as text
    set AppleScript's text item delimiters to oldDelimiters
    return joinedText
end joinList

on countVisibleWebAreas()
    set webAreaCount to 0
    tell application "System Events"
        if not (exists process "Microsoft Excel") then error "Excel accessibility process is unavailable" number -27001
        tell process "Microsoft Excel"
            repeat with w in windows
                set allItems to entire contents of w
                repeat with uiRef in allItems
                    try
                        set uiItem to contents of uiRef
                        set roleValue to value of attribute "AXRole" of uiItem
                        if roleValue is "AXWebArea" then set webAreaCount to webAreaCount + 1
                    end try
                end repeat
            end repeat
        end tell
    end tell
    return webAreaCount
end countVisibleWebAreas

on assertAddinsInactive(outputLines)
    tell application "Microsoft Excel"
        set installedNames to {}
        set addinCount to count of add ins
        repeat with i from 1 to addinCount
            set ai to add in i
            set aiName to (get name of ai)
            if (get installed of ai) is true then
                set end of installedNames to aiName
            end if
            set end of outputLines to "ADDIN=" & aiName & "|" & (get installed of ai)
        end repeat
        if (count of installedNames) is not 0 then error "Installed or active Excel add-ins: " & my joinList(installedNames, ", ") number -27002
    end tell
    return outputLines
end assertAddinsInactive

on run argv
    if (count of argv) is not 7 then error "Expected 7 arguments: mode, path, width spec, body range, topic body range, title range, header range" number -27003
    set operationMode to item 1 of argv
    set workbookPath to item 2 of argv
    set widthSpec to item 3 of argv
    set bodyRangeText to item 4 of argv
    set topicBodyRangeText to item 5 of argv
    set titleRangeText to item 6 of argv
    set headerRangeText to item 7 of argv
    if operationMode is not "noop" and operationMode is not "treatment_topic_only" and operationMode is not "treatment_preserve_wrap" then error "Unsupported operation mode" number -27004

    set outputLines to {}
    set ownedWorkbook to missing value
    set openedOwnedWorkbook to false
    set activePhase to "INITIALIZATION"
    try
        set activePhase to "EXCEL_ENVIRONMENT_GATE"
        tell application "Microsoft Excel"
            launch
            delay 1
            if (count of workbooks) is not 0 then error "A workbook was already open; user-owned workbook protection gate" number -27005
            set end of outputLines to "EXCEL_VERSION=" & version
            set end of outputLines to "EXCEL_BUILD=" & build
            set outputLines to my assertAddinsInactive(outputLines)
        end tell

        set activePhase to "PRE_OPEN_TASK_PANE_GATE"
        set preOpenWebAreas to my countVisibleWebAreas()
        if preOpenWebAreas is not 0 then error "Visible web area before workbook open; task-pane state uncertain" number -27006
        set end of outputLines to "PRE_OPEN_WEB_AREAS=" & preOpenWebAreas

        set activePhase to "OPEN_EXACT_TEMPORARY_WORKBOOK"
        tell application "Microsoft Excel"
            set ownedWorkbook to open workbook workbook file name workbookPath read only false
            set openedOwnedWorkbook to true
            delay 1
            if (count of workbooks) is not 1 then error "Controller did not isolate exactly one workbook" number -27007
            set openedPath to (get full name of ownedWorkbook)
            if openedPath is not workbookPath then error "Opened workbook path mismatch: " & openedPath number -27008
        end tell

        set activePhase to "POST_OPEN_TASK_PANE_GATE"
        set postOpenWebAreas to my countVisibleWebAreas()
        if postOpenWebAreas is not 0 then error "Visible web area after workbook open; task-pane state uncertain" number -27009
        set end of outputLines to "POST_OPEN_WEB_AREAS=" & postOpenWebAreas

        tell application "Microsoft Excel"
            if operationMode is not "noop" then
                set activePhase to "RESOLVE_TARGET_WORKSHEET"
                set targetSheet to worksheet 1 of ownedWorkbook
                set oldDelimiters to AppleScript's text item delimiters
                set AppleScript's text item delimiters to ","
                set widthItems to text items of widthSpec
                set AppleScript's text item delimiters to oldDelimiters
                repeat with widthItem in widthItems
                    set activePhase to "PARSE_WIDTH_SPECIFICATION_" & (contents of widthItem)
                    set oldDelimiters to AppleScript's text item delimiters
                    set AppleScript's text item delimiters to "="
                    set widthParts to text items of (contents of widthItem)
                    set AppleScript's text item delimiters to oldDelimiters
                    if (count of widthParts) is not 2 then error "Malformed width specification" number -27010
                    set columnLetter to item 1 of widthParts
                    set columnWidthValue to (item 2 of widthParts) as real
                    set activePhase to "RESOLVE_EXPLICIT_COLUMN_" & columnLetter
                    set columnAnchor to range (columnLetter & "1") of targetSheet
                    set explicitEntireColumn to entire column of columnAnchor
                    set activePhase to "SET_COLUMN_WIDTH_" & columnLetter
                    set column width of explicitEntireColumn to columnWidthValue
                end repeat

                set activePhase to "RESOLVE_TITLE_ENTIRE_ROW"
                set titleCells to range titleRangeText of targetSheet
                set titleEntireRow to entire row of titleCells
                set activePhase to "SET_TITLE_ROW_HEIGHT"
                set row height of titleEntireRow to 24
                set activePhase to "RESOLVE_HEADER_ENTIRE_ROW"
                set headerCells to range headerRangeText of targetSheet
                set headerEntireRow to entire row of headerCells
                set activePhase to "SET_HEADER_ROW_HEIGHT"
                set row height of headerEntireRow to 30

                if operationMode is "treatment_topic_only" and bodyRangeText is not "none" then
                    set activePhase to "RESOLVE_BODY_FOR_WRAP"
                    set bodyWrapCells to range bodyRangeText of targetSheet
                    set activePhase to "SET_BODY_UNWRAPPED"
                    set wrap text of bodyWrapCells to false
                    set activePhase to "RESOLVE_TOPIC_BODY_FOR_WRAP"
                    set topicWrapCells to range topicBodyRangeText of targetSheet
                    set activePhase to "SET_TOPIC_BODY_WRAPPED"
                    set wrap text of topicWrapCells to true
                end if

                if bodyRangeText is not "none" then
                    set activePhase to "RESOLVE_EXPLICIT_BODY_RANGE"
                    set bodyCells to range bodyRangeText of targetSheet
                    set activePhase to "RESOLVE_EXPLICIT_ENTIRE_ROW_RANGE"
                    set bodyRows to entire row of bodyCells
                    set activePhase to "AUTOFIT_EXPLICIT_ENTIRE_ROW_RANGE"
                    autofit bodyRows
                end if
            end if

            set activePhase to "EXACTLY_ONE_SAVE"
            save workbook ownedWorkbook
            set end of outputLines to "SAVE_COUNT=1"
            set end of outputLines to "SAVED_AFTER_SAVE=" & (get saved of ownedWorkbook)
            set activePhase to "CLOSE_WITHOUT_SECOND_SAVE"
            close ownedWorkbook saving no
            set openedOwnedWorkbook to false
            set end of outputLines to "CLOSED_WITHOUT_SECOND_SAVE=true"
            if (count of workbooks) is not 0 then error "Workbook remained open after exact-path close" number -27011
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
        error "GC_EXCEL_CONTROLLER|" & errorNumber & "|PHASE=" & activePhase & "|" & errorMessage number errorNumber
    end try
end run
