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
        if not (exists process "Microsoft Excel") then error "Excel accessibility process unavailable" number -27801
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

on captureExcelWindow(screenshotPath)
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
end captureExcelWindow

on run argv
    if (count of argv) is not 9 then error "Expected path, worksheet, used range, body start/end, columns, visual flag, screenshot directory, and diagnostic alignment range" number -27802
    set workbookPath to item 1 of argv
    set expectedSheetName to item 2 of argv
    set expectedUsedRange to item 3 of argv
    set bodyStart to (item 4 of argv) as integer
    set bodyEnd to (item 5 of argv) as integer
    set columnSpec to item 6 of argv
    set visualFlag to item 7 of argv
    set screenshotDirectory to item 8 of argv
    set diagnosticAlignmentRange to item 9 of argv
    set outputLines to {}
    set ownedWorkbook to missing value
    set openedOwnedWorkbook to false
    set activePhase to "INITIALIZATION"
    try
        set activePhase to "EXCEL_ENVIRONMENT_GATE"
        tell application "Microsoft Excel"
            launch
            delay 1
            if (count of workbooks) is not 0 then error "A workbook was already open; user-owned workbook protection gate" number -27803
            set end of outputLines to "EXCEL_VERSION=" & version
            set end of outputLines to "EXCEL_BUILD=" & build
            repeat with i from 1 to count of add ins
                set ai to add in i
                set aiName to (get name of ai)
                set aiInstalled to ((get installed of ai) is true)
                set end of outputLines to "ADDIN=" & aiName & "|" & aiInstalled
                if aiInstalled then error "Installed or active add-in: " & aiName number -27804
            end repeat
        end tell
        if my countVisibleWebAreas() is not 0 then error "Visible task pane before readback" number -27805

        set activePhase to "OPEN_EXACT_TREATMENT_FOR_NO_SAVE_READBACK"
        tell application "Microsoft Excel"
            set ownedWorkbook to open workbook workbook file name workbookPath read only false
            set openedOwnedWorkbook to true
            delay 1
            if (count of workbooks) is not 1 then error "Readback did not isolate exactly one workbook" number -27806
            if (get full name of ownedWorkbook) is not workbookPath then error "Readback path mismatch" number -27807
            if (count of worksheets of ownedWorkbook) is not 1 then error "Worksheet count mismatch" number -27808
            set targetSheet to worksheet 1 of ownedWorkbook
            if (get name of targetSheet) is not expectedSheetName then error "Worksheet name mismatch" number -27809
        end tell
        if my countVisibleWebAreas() is not 0 then error "Visible task pane after readback open" number -27810

        tell application "Microsoft Excel"
            set end of outputLines to "WORKBOOK_COUNT=" & (count of workbooks)
            set end of outputLines to "WORKSHEET_COUNT=" & (count of worksheets of ownedWorkbook)
            set end of outputLines to "WORKSHEET_NAME=" & (get name of targetSheet)
            set usedAddress to get address of used range of targetSheet row absolute false column absolute false
            set end of outputLines to "USED_RANGE=" & usedAddress
            set end of outputLines to "EXPECTED_USED_RANGE=" & expectedUsedRange
            set end of outputLines to "SAVED_STATE=" & (get saved of ownedWorkbook)
            repeat with columnLetter in my splitText(columnSpec, ";")
                set columnRange to entire column of range ((contents of columnLetter) & "1") of targetSheet
                set end of outputLines to "COLUMN_WIDTH_POINTS=" & (contents of columnLetter) & ":" & (get width of columnRange)
            end repeat
            set end of outputLines to "ROW_1_HEIGHT=" & (get row height of entire row of range "A1" of targetSheet)
            set end of outputLines to "ROW_2_HEIGHT=" & (get row height of entire row of range "A2" of targetSheet)
            if bodyEnd is greater than or equal to bodyStart then
                repeat with rowNumber from bodyStart to bodyEnd
                    set bodyRowRange to entire row of range ("A" & (rowNumber as text)) of targetSheet
                    set end of outputLines to "BODY_ROW_HEIGHT=" & rowNumber & ":" & (get row height of bodyRowRange)
                end repeat
                repeat with columnLetter in my splitText(columnSpec, ";")
                    set bodyColumn to range ((contents of columnLetter) & (bodyStart as text) & ":" & (contents of columnLetter) & (bodyEnd as text)) of targetSheet
                    set end of outputLines to "BODY_COLUMN_WRAP=" & (contents of columnLetter) & ":" & (get wrap text of bodyColumn)
                end repeat
            end if
            if diagnosticAlignmentRange is not "NONE" then
                set diagnosticLastRow to bodyEnd
                if diagnosticLastRow is less than 2 then set diagnosticLastRow to 2
                repeat with columnLetter in my splitText(columnSpec, ";")
                    repeat with rowNumber from 1 to diagnosticLastRow
                        set diagnosticAddress to (contents of columnLetter) & (rowNumber as text)
                        set diagnosticCellRange to range diagnosticAddress of targetSheet
                        set diagnosticHorizontal to (get horizontal alignment of diagnosticCellRange) as text
                        set diagnosticVertical to (get vertical alignment of diagnosticCellRange) as text
                        set diagnosticWrap to (get wrap text of diagnosticCellRange) as text
                        set end of outputLines to "CELL_ALIGNMENT=" & diagnosticAddress & "|" & diagnosticHorizontal & "|" & diagnosticVertical & "|" & diagnosticWrap
                    end repeat
                end repeat
            end if
            if visualFlag is "YES" then
                set zoom of active window to 60
                set window state of active window to window state maximized
                set scroll row of active window to 1
                activate
            end if
        end tell

        if visualFlag is "YES" then
            delay 2
            set activePhase to "CAPTURE_NATIVE_VISUAL_EVIDENCE"
            set shotNumber to 1
            set screenshotPath to screenshotDirectory & "/visual-" & text -2 thru -1 of ("0" & (shotNumber as text)) & "-row-1.png"
            my captureExcelWindow(screenshotPath)
            set end of outputLines to "SCREENSHOT=" & screenshotPath
            if bodyEnd is greater than 12 then
                set scrollStart to 13
                repeat while scrollStart is less than or equal to bodyEnd
                    tell application "Microsoft Excel"
                        set scroll row of active window to scrollStart
                        activate
                    end tell
                    delay 1
                    set shotNumber to shotNumber + 1
                    set screenshotPath to screenshotDirectory & "/visual-" & text -2 thru -1 of ("0" & (shotNumber as text)) & "-row-" & (scrollStart as text) & ".png"
                    my captureExcelWindow(screenshotPath)
                    set end of outputLines to "SCREENSHOT=" & screenshotPath
                    set scrollStart to scrollStart + 10
                end repeat
            end if
        end if

        tell application "Microsoft Excel"
            close ownedWorkbook saving no
            set openedOwnedWorkbook to false
            set end of outputLines to "CLOSED_WITHOUT_SAVE=true"
            if (count of workbooks) is not 0 then error "Workbook remained open after readback close" number -27811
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
        error "GC_BATCH_READBACK|" & errorNumber & "|PHASE=" & activePhase & "|" & errorMessage number errorNumber
    end try
end run
