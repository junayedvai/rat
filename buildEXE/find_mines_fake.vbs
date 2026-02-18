' Minesweeper in simplified VBScript

' Game initialization
Dim board(5, 5)
Dim mines(5, 5)
Dim i, j, row, column
Dim mine_count, max_mines, game_over

' Configuration
max_mines = 5
mine_count = 0
game_over = False

' Initialize the board (without mines)
For i = 0 To 5
    For j = 0 To 5
        board(i, j) = 0
    Next
Next

' Place mines randomly
Do While mine_count < max_mines
    row = Int(Rnd * 5)
    column = Int(Rnd * 5)
    If mines(row, column) = 0 Then
        mines(row, column) = 1
        mine_count = mine_count + 1
    End If
Loop

' Display instructions
MsgBox "Welcome to Minesweeper! You must avoid the mines. Use the coordinates (row,column) to select.", vbInformation, "Instructions"

' Function to check if the selected cell is a mine
Function IsMine(row, column)
    If mines(row, column) = 1 Then
        IsMine = True
    Else
        IsMine = False
    End If
End Function

' Main game loop
Do While Not game_over
    ' Ask the player for the cell coordinates
    row = InputBox("Enter the row (0-5):", "Row Selection")
    column = InputBox("Enter the column (0-5):", "Column Selection")
    
    ' Validate inputs (make sure they're numbers)
    If IsNumeric(row) And IsNumeric(column) Then
        row = CInt(row)
        column = CInt(column)
        
        ' Validate if the coordinates are in the correct range
        If row < 0 Or row > 5 Or column < 0 Or column > 5 Then
            MsgBox "Coordinates must be between 0 and 5. Try again.", vbExclamation, "Error"
        Else
            ' Check if the player has selected a mine
            If IsMine(row, column) Then
                MsgBox "BOOM! You stepped on a mine. Game Over.", vbCritical, "You Lost"
                game_over = True
            Else
                MsgBox "Well done! It's not a mine. Keep searching.", vbInformation, "Keep Playing"
            End If
        End If
    Else
        MsgBox "Please enter valid numbers for the row and column.", vbExclamation, "Input Error"
    End If
Loop

MsgBox "End of Game", vbInformation, "Game Over"
