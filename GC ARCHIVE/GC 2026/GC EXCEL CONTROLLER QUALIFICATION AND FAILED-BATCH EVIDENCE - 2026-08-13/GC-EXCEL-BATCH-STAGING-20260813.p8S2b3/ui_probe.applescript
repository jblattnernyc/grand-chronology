tell application "Microsoft Excel"
    launch
end tell
delay 1
set windowCount to 0
set webAreaCount to 0
set taskMarkers to {}
tell application "System Events"
    if not (exists process "Microsoft Excel") then error "Excel accessibility process is unavailable"
    tell process "Microsoft Excel"
        set windowCount to count of windows
        repeat with w in windows
            set allItems to entire contents of w
            repeat with uiRef in allItems
                try
                    set uiItem to contents of uiRef
                    set roleValue to value of attribute "AXRole" of uiItem
                    set titleValue to ""
                    try
                        set titleValue to value of attribute "AXTitle" of uiItem
                    end try
                    set descriptionValue to ""
                    try
                        set descriptionValue to value of attribute "AXDescription" of uiItem
                    end try
                    if roleValue is "AXWebArea" then
                        set webAreaCount to webAreaCount + 1
                        set end of taskMarkers to roleValue & "|" & titleValue & "|" & descriptionValue
                    end if
                end try
            end repeat
        end repeat
    end tell
end tell
tell application "Microsoft Excel" to quit saving no
set AppleScript's text item delimiters to (ASCII character 10)
return "WINDOW_COUNT=" & windowCount & (ASCII character 10) & "WEB_AREA_COUNT=" & webAreaCount & (ASCII character 10) & (taskMarkers as text)
