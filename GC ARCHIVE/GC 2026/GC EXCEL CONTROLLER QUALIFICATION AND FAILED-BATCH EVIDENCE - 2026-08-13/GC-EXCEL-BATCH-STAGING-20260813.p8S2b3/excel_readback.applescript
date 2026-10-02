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
        if not (exists process "Microsoft Excel") then error "Excel accessibility process is unavailable" number -27101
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
            if (get installed of ai) is true then set end of installedNames to aiName
            set end of outputLines to "ADDIN=" & aiName & "|" & (get installed of ai)
        end repeat
        if (count of installedNames) is not 0 then error "Installed or active Excel add-ins: " & my joinList(installedNames, ", ") number -27102
    end tell
    return outputLines
end assertAddinsInactive

on run argv
    if (count of argv) is not 8 then error "Expected 8 arguments: path, column letters, body range, used range, scroll rows, screenshot dir, visual flag, zoom" number -27103
    set workbookPath to item 1 of argv
    set columnLettersText to item 2 of argv
    set bodyRangeText to item 3 of argv
    set expectedUsedRange to item 4 of argv
    set scrollRowsText to item 5 of argv
    set screenshotDirectory to item 6 of argv
    set visualFlag to item 7 of argv
    set requestedZoom to (item 8 of argv) as integer
    set bodyStartNumber to missing value
    set bodyEndNumber to missing value
    if bodyRangeText is not "none" then
        set colonPosition to offset of ":" in bodyRangeText
        set bodyStartNumber to (text 2 thru (colonPosition - 1) of bodyRangeText) as integer
        set bodyEndCell to text (colonPosition + 1) thru -1 of bodyRangeText
        set bodyEndNumber to (text 2 thru -1 of bodyEndCell) as integer
    end if
    set outputLines to {}
    set ownedWorkbook to missing value
    set openedOwnedWorkbook to false
    try
        tell application "Microsoft Excel"
            launch
            delay 1
            if (count of workbooks) is not 0 then error "A workbook was already open; user-owned workbook protection gate" number -27104
            set end of outputLines to "EXCEL_VERSION=" & version
            set end of outputLines to "EXCEL_BUILD=" & build
            set outputLines to my assertAddinsInactive(outputLines)
        end tell
        set preOpenWebAreas to my countVisibleWebAreas()
        if preOpenWebAreas is not 0 then error "Visible web area before workbook open; task-pane state uncertain" number -27105
        set end of outputLines to "PRE_OPEN_WEB_AREAS=" & preOpenWebAreas

        tell application "Microsoft Excel"
            set ownedWorkbook to open workbook workbook file name workbookPath read only false
            set openedOwnedWorkbook to true
            delay 1
            if (count of workbooks) is not 1 then error "Controller did not isolate exactly one workbook" number -27106
            set openedPath to (get full name of ownedWorkbook)
            if openedPath is not workbookPath then error "Opened workbook path mismatch: " & openedPath number -27107
        end tell
        set postOpenWebAreas to my countVisibleWebAreas()
        if postOpenWebAreas is not 0 then error "Visible web area after workbook open; task-pane state uncertain" number -27108
        set end of outputLines to "POST_OPEN_WEB_AREAS=" & postOpenWebAreas

        tell application "Microsoft Excel"
            set targetSheet to worksheet 1 of ownedWorkbook
            set workbookCount to count of workbooks
            set worksheetCount to count of worksheets of ownedWorkbook
            set usedAddress to get address of used range of targetSheet row absolute false column absolute false
            if usedAddress is not expectedUsedRange then error "Used range mismatch: " & usedAddress number -27109
            set end of outputLines to "WORKBOOK_COUNT=" & workbookCount
            set end of outputLines to "WORKSHEET_COUNT=" & worksheetCount
            set end of outputLines to "USED_RANGE=" & usedAddress
            set end of outputLines to "SAVED_STATE=" & (get saved of ownedWorkbook)
            set end of outputLines to "ROW_HEIGHT_1=" & (get row height of range "1:1" of targetSheet)
            set end of outputLines to "ROW_HEIGHT_2=" & (get row height of range "2:2" of targetSheet)

            set oldDelimiters to AppleScript's text item delimiters
            set AppleScript's text item delimiters to ","
            set columnLetters to text items of columnLettersText
            set AppleScript's text item delimiters to oldDelimiters
            repeat with columnLetter in columnLetters
                set colText to contents of columnLetter
                set end of outputLines to "COLUMN_WIDTH_POINTS_" & colText & "=" & (get width of range (colText & ":" & colText) of targetSheet)
                if bodyRangeText is not "none" then
                    set wrapValue to get wrap text of range (colText & (bodyStartNumber as text) & ":" & colText & (bodyEndNumber as text)) of targetSheet
                    set end of outputLines to "WRAP_" & colText & "=" & wrapValue
                end if
            end repeat

            if bodyRangeText is not "none" then
                repeat with rowNumber from bodyStartNumber to bodyEndNumber
                    set end of outputLines to "ROW_HEIGHT_" & rowNumber & "=" & (get row height of range ((rowNumber as text) & ":" & (rowNumber as text)) of targetSheet)
                end repeat
            end if

            if visualFlag is "true" then
                set zoom of active window to requestedZoom
                set window state of active window to window state maximized
                activate
                delay 1
                set oldDelimiters to AppleScript's text item delimiters
                set AppleScript's text item delimiters to ","
                set scrollRows to text items of scrollRowsText
                set AppleScript's text item delimiters to oldDelimiters
                set shotIndex to 0
                repeat with scrollRowText in scrollRows
                    set shotIndex to shotIndex + 1
                    set scroll row of active pane of active window to (contents of scrollRowText as integer)
                    set scroll column of active pane of active window to 1
                    activate
                    delay 1
                    tell application "System Events" to tell process "Microsoft Excel"
                        set windowPosition to position of window 1
                        set windowSize to size of window 1
                    end tell
                    set captureRegion to (item 1 of windowPosition as text) & "," & (item 2 of windowPosition as text) & "," & (item 1 of windowSize as text) & "," & (item 2 of windowSize as text)
                    set shotPath to screenshotDirectory & "/visual-" & (shotIndex as text) & "-row-" & (contents of scrollRowText) & ".png"
                    do shell script "/usr/sbin/screencapture -x -R" & quoted form of captureRegion & " " & quoted form of shotPath
                    set end of outputLines to "SCREENSHOT=" & shotPath
                end repeat
            end if

            close ownedWorkbook saving no
            set openedOwnedWorkbook to false
            if (count of workbooks) is not 0 then error "Workbook remained open after no-save close" number -27110
            quit saving no
        end tell
        set end of outputLines to "TASK_PANE_STATE=NONE"
        set end of outputLines to "CLOSE_SAVE_COUNT=0"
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
        error "GC_EXCEL_READBACK|" & errorNumber & "|" & errorMessage number errorNumber
    end try
end run
